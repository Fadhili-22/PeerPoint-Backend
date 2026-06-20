"""Authorization helpers for the user_roles membership model."""

from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models import User, UserRole, UserRoleAssignment


def get_active_role_assignments(db: Session, user_id: int) -> list[UserRoleAssignment]:
    return (
        db.query(UserRoleAssignment)
        .filter(
            UserRoleAssignment.user_id == user_id,
            UserRoleAssignment.is_active.is_(True),
        )
        .all()
    )


def get_active_roles_from_user(user: User) -> list[UserRole]:
    return [
        assignment.role
        for assignment in user.role_assignments
        if assignment.is_active
    ]


def get_active_role_values(db: Session, user_id: int) -> list[str]:
    return [role.value for role in _get_active_roles(db, user_id)]


def _get_active_roles(db: Session, user_id: int) -> list[UserRole]:
    assignments = get_active_role_assignments(db, user_id)
    return [assignment.role for assignment in assignments]


def user_has_active_role(db: Session, user_id: int, role: UserRole) -> bool:
    return role in _get_active_roles(db, user_id)


def user_has_any_active_role(db: Session, user_id: int, roles: tuple[UserRole, ...]) -> bool:
    active_roles = set(_get_active_roles(db, user_id))
    return bool(active_roles.intersection(roles))


def grant_role(
    db: Session,
    *,
    user_id: int,
    role: UserRole,
    granted_by: int | None = None,
    allow_admin_bootstrap: bool = False,
) -> UserRoleAssignment:
    """Insert an active user_roles row. Admin grants require an existing admin grantor."""
    if role == UserRole.admin:
        if granted_by is None:
            if not allow_admin_bootstrap:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Admin roles can only be granted via seed scripts or by an existing admin",
                )
        elif not user_has_active_role(db, granted_by, UserRole.admin):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only an existing admin may grant the admin role",
            )

    existing = (
        db.query(UserRoleAssignment)
        .filter(
            UserRoleAssignment.user_id == user_id,
            UserRoleAssignment.role == role,
            UserRoleAssignment.is_active.is_(True),
        )
        .first()
    )
    if existing:
        return existing

    assignment = UserRoleAssignment(
        user_id=user_id,
        role=role,
        is_active=True,
        granted_by=granted_by,
    )
    db.add(assignment)
    return assignment


def grant_counsellor_role(
    db: Session,
    *,
    user_id: int,
    granted_by: int,
) -> UserRoleAssignment:
    """Additive counsellor promotion — leaves an existing active student role untouched."""
    if not user_has_active_role(db, granted_by, UserRole.admin):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only an existing admin may promote users to counsellor",
        )

    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    assignment = grant_role(
        db,
        user_id=user_id,
        role=UserRole.counsellor,
        granted_by=granted_by,
    )

    # Update non-authoritative primary context hint for UI defaults.
    user.role = UserRole.counsellor
    return assignment


def revoke_role(
    db: Session,
    *,
    user_id: int,
    role: UserRole,
) -> UserRoleAssignment | None:
    assignment = (
        db.query(UserRoleAssignment)
        .filter(
            UserRoleAssignment.user_id == user_id,
            UserRoleAssignment.role == role,
            UserRoleAssignment.is_active.is_(True),
        )
        .first()
    )
    if assignment is None:
        return None

    assignment.is_active = False
    assignment.revoked_at = datetime.now(timezone.utc)
    return assignment


def compute_login_redirect(roles: list[str], is_verified: bool) -> str:
    role_set = set(roles)
    if UserRole.admin.value in role_set:
        return "/admin"
    if UserRole.counsellor.value in role_set:
        return "/counsellor" if is_verified else "/pending-approval"
    return "/student"

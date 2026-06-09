"""add test user

Revision ID: cc589379d15b
Revises: 124a5b23ecac
Create Date: 2026-06-09 22:23:17.112042

"""

import uuid
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

from app.domains.user.role import RoleEnum
from app.utils.hash import hash

# revision identifiers, used by Alembic.
revision: str = "cc589379d15b"
down_revision: Union[str, Sequence[str], None] = "124a5b23ecac"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    conn = op.get_bind()

    user_id = uuid.uuid4()
    user_password = "Test123!@"
    user_hashed = hash(user_password)
    conn.execute(
        sa.text("""
            INSERT INTO users (id, full_name, email, password_hash, role)
            VALUES (:id, :full_name, :email, :password_hash, :role)
        """),
        {
            "id": user_id,
            "full_name": "Default User",
            "email": "user@example.com",
            "password_hash": user_hashed,
            "role": RoleEnum.USER.value,
        },
    )

    conn.execute(
        sa.text("""
            INSERT INTO accounts (user_id, balance)
            VALUES (:user_id, 0)
        """),
        {"user_id": user_id},
    )

    admin_password = "Admin123!@"
    admin_hashed = hash(admin_password)
    conn.execute(
        sa.text("""
            INSERT INTO users (full_name, email, password_hash, role)
            VALUES (:full_name, :email, :password_hash, :role)
        """),
        {
            "full_name": "Admin User",
            "email": "admin@example.com",
            "password_hash": admin_hashed,
            "role": RoleEnum.ADMIN.value,
        },
    )


def downgrade() -> None:
    """Downgrade schema."""
    conn = op.get_bind()
    conn.execute(
        sa.text("""
            DELETE FROM accounts
            WHERE user_id = (SELECT id FROM users WHERE email = 'user@example.com')
        """)
    )

    conn.execute(
        sa.text(
            "DELETE FROM users WHERE email IN ('admin@example.com', 'user@example.com')"
        )
    )

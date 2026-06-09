from typing import TYPE_CHECKING

from sqlalchemy import Enum, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.domains.user.role import RoleEnum
from app.models.base import Base

if TYPE_CHECKING:
    from app.models.account import AccountModel
    from app.models.payment import PaymentModel


class UserModel(Base):
    __tablename__ = "users"

    full_name: Mapped[str] = mapped_column(String(255), nullable=False)

    email: Mapped[str] = mapped_column(String(254), nullable=False, unique=True)

    password_hash: Mapped[str] = mapped_column(Text(), nullable=False)

    role: Mapped[RoleEnum] = mapped_column(
        Enum(
            RoleEnum,
            values_callable=lambda x: [e.value for e in x],
        ),
        nullable=False,
        default=RoleEnum.USER,
    )

    # Relations
    # ------------------------------------------------------
    accounts: Mapped[list["AccountModel"]] = relationship(back_populates="user")

    payments: Mapped[list["PaymentModel"]] = relationship(back_populates="user")
    # ------------------------------------------------------

    def as_dict(self):
        return {
            "id": str(self.id),
            "full_name": self.full_name,
            "email": self.email,
            "password_hash": self.password_hash,
            "role": self.role,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

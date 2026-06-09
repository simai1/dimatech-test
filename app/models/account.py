import uuid
from typing import TYPE_CHECKING

from sqlalchemy import UUID, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.payment import PaymentModel
    from app.models.user import UserModel


class AccountModel(Base):
    __tablename__ = "accounts"

    balance: Mapped[int] = mapped_column(Integer, nullable=False)

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # Relations
    # ------------------------------------------------------
    user: Mapped["UserModel"] = relationship(back_populates="accounts")

    payments: Mapped[list["PaymentModel"]] = relationship(back_populates="account")
    # ------------------------------------------------------

    def as_dict(self):
        return {
            "id": str(self.id),
            "balance": self.balance,
            "user_id": str(self.user_id),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

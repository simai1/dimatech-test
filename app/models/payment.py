import uuid
from typing import TYPE_CHECKING

from sqlalchemy import UUID, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.account import AccountModel
    from app.models.user import UserModel


class PaymentModel(Base):
    __tablename__ = "payments"

    transaction_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), nullable=False, unique=True
    )

    amount: Mapped[int] = mapped_column(Integer, nullable=False)

    account_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("accounts.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # Relations
    # ------------------------------------------------------
    account: Mapped["AccountModel"] = relationship(back_populates="payments")

    user: Mapped["UserModel"] = relationship(back_populates="payments")
    # ------------------------------------------------------

    def as_dict(self):
        return {
            "id": str(self.id),
            "transaction_id": str(self.transaction_id),
            "amount": self.amount,
            "account_id": str(self.account_id),
            "user_id": str(self.user_id),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

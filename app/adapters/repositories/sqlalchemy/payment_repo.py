import uuid
from typing import Optional

from sqlalchemy import desc, exists, select, text
from sqlalchemy.ext.asyncio import AsyncSession

from app.domains.payment.payment import CreatePayment, Payment
from app.domains.payment.payment_repo_port import PaymentRepoPort
from app.models.payment import PaymentModel


class PaymentRepo(PaymentRepoPort):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, payment: CreatePayment) -> Payment:
        payment_model = PaymentModel(
            transaction_id=payment.transaction_id,
            account_id=payment.account_id,
            user_id=payment.user_id,
            amount=payment.amount,
        )

        self.session.add(payment_model)
        await self.session.commit()
        await self.session.refresh(payment_model)

        return Payment(**payment_model.as_dict())

    async def get_by_transaction_id(
        self, transaction_id: uuid.UUID
    ) -> Optional[Payment]:
        stmt = select(PaymentModel).where(PaymentModel.transaction_id == transaction_id)

        result = await self.session.execute(stmt)
        payment_model = result.scalar_one_or_none()

        return Payment(**payment_model.as_dict()) if payment_model else None

    async def exists_by_transaction_id(self, transaction_id: uuid.UUID) -> bool:
        stmt = select(exists().where(PaymentModel.transaction_id == transaction_id))

        result = await self.session.execute(stmt)

        return bool(result.scalar())

    async def get_by_user_id(self, user_id: uuid.UUID) -> list[Payment]:
        stmt = (
            select(PaymentModel)
            .where(PaymentModel.user_id == user_id)
            .order_by(desc(text("created_at")))
        )

        result = await self.session.execute(stmt)
        payment_models = result.scalars().all()

        return [Payment(**payment_model.as_dict()) for payment_model in payment_models]

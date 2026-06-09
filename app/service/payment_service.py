import uuid

from app.core.errors import AlreadyUsedError
from app.domains.payment.payment import CreatePayment, Payment
from app.domains.payment.payment_repo_port import PaymentRepoPort
from app.domains.payment.payment_service_port import PaymentServicePort


class PaymentService(PaymentServicePort):
    def __init__(self, repo: PaymentRepoPort):
        self.repo = repo

    async def create_payment(
        self,
        transaction_id: uuid.UUID,
        account_id: uuid.UUID,
        user_id: uuid.UUID,
        amount: int,
    ) -> Payment:
        if await self.repo.exists_by_transaction_id(transaction_id):
            raise AlreadyUsedError("transaction")

        payment = CreatePayment(
            transaction_id=transaction_id,
            account_id=account_id,
            user_id=user_id,
            amount=amount,
        )

        return await self.repo.create(payment)

    async def get_user_payments(self, user_id: uuid.UUID) -> list[Payment]:
        return await self.repo.get_by_user_id(user_id)

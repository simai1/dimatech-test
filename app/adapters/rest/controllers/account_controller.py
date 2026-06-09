import uuid

from app.adapters.rest.dto.account_dto import AccountDto
from app.domains.account.account_service_port import AccountServicePort


class AccountController:
    def __init__(self, service: AccountServicePort):
        self.service = service

    async def get_user_accounts(self, user_id: uuid.UUID) -> list[AccountDto]:
        accounts = await self.service.get_user_accounts(user_id)
        return [AccountDto.from_domain(acc) for acc in accounts]

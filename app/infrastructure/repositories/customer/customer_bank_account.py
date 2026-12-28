from app.domain.customers.entities.customer_bank_account import (
    CustomerBankAccount,
)
from app.infrastructure.models.customer.customer_bank_accounts import (
    CustomerBankAccountModel,
)
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyCustomerBankAccountRepository(BaseAlchemyRepository):
    def get_by_customer_id(
        self,
        customer_id: int,
    ) -> CustomerBankAccount | None:
        """
        Get bank account assignment of the customer

        Args:
            customer_id: Customer ID

        Returns:
            CustomerBankAccount entity if found, else None
        """

        model = (
            self.db
                .query(CustomerBankAccountModel)
                .filter(CustomerBankAccountModel.customer_id == customer_id)
                .first()
        )

        if model is None:
            return None

        return self._to_entity(model)

    def save(
        self,
        customer_bank_account: CustomerBankAccount,
    ) -> CustomerBankAccount:
        """
        Save new bank account assignment; a stored assignment cannot be
        changed, so an existing one is returned unchanged

        Args:
            customer_bank_account: CustomerBankAccount entity to save

        Returns:
            Saved customer bank account entity
        """

        if customer_bank_account.id is None:
            return self._insert(customer_bank_account)

        return customer_bank_account

    def _insert(
        self,
        customer_bank_account: CustomerBankAccount,
    ) -> CustomerBankAccount:
        model = CustomerBankAccountModel(
            customer_id=customer_bank_account.customer_id,
            bank_account_id=customer_bank_account.bank_account_id,
        )
        self.db.add(model)
        self.db.flush()
        self.db.refresh(model)

        return self._to_entity(model)

    @staticmethod
    def _to_entity(model: CustomerBankAccountModel) -> CustomerBankAccount:
        return CustomerBankAccount(
            id=model.id,
            customer_id=model.customer_id,
            bank_account_id=model.bank_account_id,
        )

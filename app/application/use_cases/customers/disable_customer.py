from app.application.constants.use_case import UseCase
from app.application.exceptions.customer import (
    CustomerInactiveError,
    CustomerNotFoundError,
)
from app.application.security.authorize import authorize
from app.domain.customers.exceptions import customer as customer_errors
from app.domain.customers.repositories.customer import CustomerRepository
from app.domain.shared.constants.entity_type import EntityType


class DisableCustomer:

    def __init__(self, customer_repository: CustomerRepository) -> None:
        """
        Initialize use-case

        Args:
            customer_repository: Customer repository
        """
        self.customer_repository = customer_repository

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_DISABLE)
    def execute(self, customer_id: int) -> None:
        """
        Disable a customer; it cannot be activated again

        Args:
            customer_id: Customer ID

        Raises:
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer is already disabled
        """
        customer = self.customer_repository.get(customer_id)

        if customer is None:
            raise CustomerNotFoundError("Customer does not exist")

        try:
            customer.disable()
        except customer_errors.CustomerInactiveError as e:
            raise CustomerInactiveError from e

        self.customer_repository.save(customer)

from app.application.constants.use_case import UseCase
from app.application.dto.person.person import PersonOut
from app.application.exceptions.customer import CustomerPersonNotFoundError
from app.application.security.authorize import authorize
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.persons.retrieve_person import RetrievePerson
from app.domain.customers.repositories.customer_person import (
    CustomerPersonRepository,
)
from app.domain.shared.constants.entity_type import EntityType


class RetrieveCustomerPerson:

    def __init__(
        self,
        customer_person_repository: CustomerPersonRepository,
        retrieve_customer: RetrieveCustomer,
        retrieve_person: RetrievePerson,
    ) -> None:
        """
        Initialize use-case

        Args:
            customer_person_repository: Customer person repository
            retrieve_customer: Retrieve customer use-case
            retrieve_person: Retrieve person use-case
        """
        self.customer_person_repository = customer_person_repository
        self.retrieve_customer = retrieve_customer
        self.retrieve_person = retrieve_person

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_RETRIEVE_PERSON)
    def execute(self, customer_id: int) -> PersonOut:
        """
        Retrieve the customer's person with the details of its type

        Args:
            customer_id: Customer ID

        Returns:
            The customer's person

        Raises:
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer has been disabled
            CustomerPersonNotFoundError: If the customer has no person
            PersonNotFoundError: If the assigned person or its type-specific
                details do not exist
        """
        customer = self.retrieve_customer.execute(customer_id)

        customer_person = self.customer_person_repository.get_by_customer_id(
            customer.id
        )

        if customer_person is None:
            raise CustomerPersonNotFoundError("Customer has no person details")

        return self.retrieve_person.execute(customer_person.person_id)

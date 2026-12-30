from app.application.constants.use_case import UseCase
from app.application.dto.person.person import PersonOut
from app.application.dto.user.user_customer import UserCustomerIn
from app.application.exceptions.user import UserCustomerNotFoundError
from app.application.security.authorize import authorize
from app.application.use_cases.customers.retrieve_customer_person import (
    RetrieveCustomerPerson,
)
from app.domain.shared.constants.entity_type import EntityType
from app.domain.users.repositories.user_customer import (
    UserCustomerRepository,
)


class RetrieveUserCustomerPerson:

    def __init__(
        self,
        user_customer_repository: UserCustomerRepository,
        retrieve_customer_person: RetrieveCustomerPerson,
    ) -> None:
        """
        Initialize use-case

        Args:
            user_customer_repository: User customer repository
            retrieve_customer_person: Retrieve customer person use-case
        """
        self.user_customer_repository = user_customer_repository
        self.retrieve_customer_person = retrieve_customer_person

    @authorize(
        EntityType.CUSTOMERS,
        UseCase.CUSTOMERS_RETRIEVE_USER_CUSTOMER_PERSON,
    )
    def execute(self, dto: UserCustomerIn) -> PersonOut:
        """
        Retrieve person details of the user's customer

        Args:
            dto: DTO carrying user id and customer id

        Returns:
            The customer's person with the details of its type

        Raises:
            UserCustomerNotFoundError: If the customer is not assigned to the
                user
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer has been disabled
            CustomerPersonNotFoundError: If the customer has no person
            PersonNotFoundError: If the assigned person or its type-specific
                details do not exist
        """
        user_customer = self.user_customer_repository.get(
            dto.user_id,
            dto.customer_id,
        )

        if user_customer is None:
            raise UserCustomerNotFoundError(
                "Customer is not assigned to user"
            )

        return self.retrieve_customer_person.execute(dto.customer_id)

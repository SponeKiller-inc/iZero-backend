from app.application.constants.use_case import UseCase
from app.application.dto.person.person import PersonOut
from app.application.dto.user.user_customer_person import (
    UserCustomerPersonIn,
)
from app.application.exceptions.user import UserCustomerNotFoundError
from app.application.security.authorize import authorize
from app.application.use_cases.customers.change_customer_person import (
    ChangeCustomerPerson,
)
from app.domain.shared.constants.entity_type import EntityType
from app.domain.users.repositories.user_customer import (
    UserCustomerRepository,
)


class ChangeUserCustomerPerson:

    def __init__(
        self,
        user_customer_repository: UserCustomerRepository,
        change_customer_person: ChangeCustomerPerson,
    ) -> None:
        """
        Initialize use-case

        Args:
            user_customer_repository: User customer repository
            change_customer_person: Change customer person use-case
        """
        self.user_customer_repository = user_customer_repository
        self.change_customer_person = change_customer_person

    @authorize(
        EntityType.CUSTOMERS,
        UseCase.CUSTOMERS_CHANGE_USER_CUSTOMER_PERSON,
    )
    def execute(self, dto: UserCustomerPersonIn) -> PersonOut:
        """
        Change person details of the user's customer

        Args:
            dto: DTO carrying user id and customer id with the person details

        Returns:
            The changed person with the details of its type

        Raises:
            UserCustomerNotFoundError: If the customer is not assigned to the
                user
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer has been disabled
            CustomerPersonNotFoundError: If the customer has no person
            PersonNotFoundError: If the assigned person or its type-specific
                details do not exist
            PersonTypeChangeNotAllowedError: If the details belong to another
                person type
            PhoneValidationError: If a phone is incomplete, its calling code
                does not exist or the number has invalid format
            EmailValidationError: If an e-mail address has invalid format
            AddressNotFoundError: If an address does not exist
            AddressTypeNotFoundError: If an address type does not exist
            PersonValidationError: If person details violate the rules of the
                person type
        """
        user_customer = self.user_customer_repository.get(
            dto.user_id,
            dto.customer_person.customer_id,
        )

        if user_customer is None:
            raise UserCustomerNotFoundError(
                "Customer is not assigned to user"
            )

        return self.change_customer_person.execute(dto.customer_person)

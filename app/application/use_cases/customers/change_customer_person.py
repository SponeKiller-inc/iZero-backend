from app.application.constants.use_case import UseCase
from app.application.dto.customer.customer_person import CustomerPersonIn
from app.application.dto.person.company import CompanyIn
from app.application.dto.person.entrepreneur import EntrepreneurIn
from app.application.dto.person.natural_person import NaturalPersonIn
from app.application.dto.person.person import PersonOut
from app.application.exceptions.customer import CustomerPersonNotFoundError
from app.application.security.authorize import authorize
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.persons.change_company import ChangeCompany
from app.application.use_cases.persons.change_entrepreneur import (
    ChangeEntrepreneur,
)
from app.application.use_cases.persons.change_natural_person import (
    ChangeNaturalPerson,
)
from app.domain.customers.repositories.customer_person import (
    CustomerPersonRepository,
)
from app.domain.shared.constants.entity_type import EntityType


class ChangeCustomerPerson:

    def __init__(
        self,
        customer_person_repository: CustomerPersonRepository,
        retrieve_customer: RetrieveCustomer,
        change_natural_person: ChangeNaturalPerson,
        change_entrepreneur: ChangeEntrepreneur,
        change_company: ChangeCompany,
    ) -> None:
        """
        Initialize use-case

        Args:
            customer_person_repository: Customer person repository
            retrieve_customer: Retrieve customer use-case
            change_natural_person: Change natural person use-case
            change_entrepreneur: Change entrepreneur use-case
            change_company: Change company use-case
        """
        self.customer_person_repository = customer_person_repository
        self.retrieve_customer = retrieve_customer
        self.change_natural_person = change_natural_person
        self.change_entrepreneur = change_entrepreneur
        self.change_company = change_company

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_CHANGE_PERSON)
    def execute(self, dto: CustomerPersonIn) -> PersonOut:
        """
        Change person details of the customer; the person type cannot be
        changed

        Args:
            dto: DTO carrying customer id and changed person details

        Returns:
            The changed person with the details of its type

        Raises:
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
        customer = self.retrieve_customer.execute(dto.customer_id)

        customer_person = self.customer_person_repository.get_by_customer_id(
            customer.id
        )

        if customer_person is None:
            raise CustomerPersonNotFoundError("Customer has no person")


        match dto.person:
            case NaturalPersonIn():
                return self.change_natural_person.execute(
                    customer_person.person_id,
                    dto.person,
                )
            case EntrepreneurIn():
                return self.change_entrepreneur.execute(
                    customer_person.person_id, dto.person
                )
            case CompanyIn():
                return self.change_company.execute(
                    customer_person.person_id, dto.person
                )

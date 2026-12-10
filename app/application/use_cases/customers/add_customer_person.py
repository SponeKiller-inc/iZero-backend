from app.application.constants.use_case import UseCase
from app.application.dto.customer.customer_person import CustomerPersonIn
from app.application.dto.person.company import CompanyIn
from app.application.dto.person.entrepreneur import EntrepreneurIn
from app.application.dto.person.natural_person import NaturalPersonIn
from app.application.dto.person.person import PersonOut
from app.application.exceptions.customer import (
    CustomerPersonAlreadyExistsError,
)
from app.application.security.authorize import authorize
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.persons.add_company import AddCompany
from app.application.use_cases.persons.add_entrepreneur import AddEntrepreneur
from app.application.use_cases.persons.add_natural_person import (
    AddNaturalPerson,
)
from app.domain.customers.entities.customer_person import CustomerPerson
from app.domain.customers.repositories.customer_person import (
    CustomerPersonRepository,
)
from app.domain.shared.constants.entity_type import EntityType


class AddCustomerPerson:

    def __init__(
        self,
        customer_person_repository: CustomerPersonRepository,
        retrieve_customer: RetrieveCustomer,
        add_natural_person: AddNaturalPerson,
        add_entrepreneur: AddEntrepreneur,
        add_company: AddCompany,
    ) -> None:
        """
        Initialize use-case

        Args:
            customer_person_repository: Customer person repository
            retrieve_customer: Retrieve customer use-case
            add_natural_person: Add natural person use-case
            add_entrepreneur: Add entrepreneur use-case
            add_company: Add company use-case
        """
        self.customer_person_repository = customer_person_repository
        self.retrieve_customer = retrieve_customer
        self.add_natural_person = add_natural_person
        self.add_entrepreneur = add_entrepreneur
        self.add_company = add_company

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_ADD_PERSON)
    def execute(self, dto: CustomerPersonIn) -> PersonOut:
        """
        Add person details of the customer

        Args:
            dto: DTO carrying customer id and person details of the
                requested type

        Returns:
            The added person with the details of its type

        Raises:
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer has been disabled
            CustomerPersonAlreadyExistsError: If the customer already has
                a person
            PersonNotFoundError: If the added person cannot be read back
            PhoneValidationError: If a phone is incomplete, its calling code
                does not exist or the number has invalid format
            EmailValidationError: If an e-mail address has invalid format
            AddressNotFoundError: If an address does not exist
            AddressTypeNotFoundError: If an address type does not exist
            PersonValidationError: If person details violate the business
                rules.
        """
        customer = self.retrieve_customer.execute(dto.customer_id)

        customer_person = self.customer_person_repository.get_by_customer_id(
            customer.id
        )

        if customer_person is not None:
            raise CustomerPersonAlreadyExistsError(
                "Customer already has a person"
            )

        match dto.person:
            case NaturalPersonIn():
                person = self.add_natural_person.execute(dto.person)
            case EntrepreneurIn():
                person = self.add_entrepreneur.execute(dto.person)
            case CompanyIn():
                person = self.add_company.execute(dto.person)

        customer_person = CustomerPerson.assign(
            customer_id=customer.id,
            person_id=person.id,
        )

        self.customer_person_repository.save(customer_person)

        return person

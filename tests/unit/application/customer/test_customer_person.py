from dataclasses import replace
from datetime import date

import pytest

from app.application.dto.customer.customer_person import CustomerPersonIn
from app.application.dto.person.company import CompanyIn
from app.application.dto.person.entrepreneur import EntrepreneurIn
from app.application.dto.person.natural_person import NaturalPersonIn
from app.application.use_cases.addresses.retrieve_address import (
    RetrieveAddress,
)
from app.application.use_cases.contacts.retrieve_email import RetrieveEmail
from app.application.use_cases.contacts.retrieve_phone import RetrievePhone
from app.application.use_cases.customers.add_customer_person import (
    AddCustomerPerson,
)
from app.application.use_cases.customers.change_customer_person import (
    ChangeCustomerPerson,
)
from app.application.use_cases.customers.create_customer import (
    CreateCustomer,
)
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.customers.retrieve_customer_person import (
    RetrieveCustomerPerson,
)
from app.application.use_cases.persons.add_company import AddCompany
from app.application.use_cases.persons.add_entrepreneur import AddEntrepreneur
from app.application.use_cases.persons.add_natural_person import (
    AddNaturalPerson,
)
from app.application.use_cases.persons.assign_person_address import (
    AssignPersonAddress,
)
from app.application.use_cases.persons.change_company import ChangeCompany
from app.application.use_cases.persons.change_entrepreneur import (
    ChangeEntrepreneur,
)
from app.application.use_cases.persons.change_natural_person import (
    ChangeNaturalPerson,
)
from app.application.use_cases.persons.retrieve_company import (
    RetrieveCompany,
)
from app.application.use_cases.persons.retrieve_entrepreneur import (
    RetrieveEntrepreneur,
)
from app.application.use_cases.persons.retrieve_natural_person import (
    RetrieveNaturalPerson,
)
from app.application.use_cases.persons.retrieve_person import RetrievePerson
from app.application.use_cases.persons.retrieve_person_addresses import (
    RetrievePersonAddresses,
)
from app.infrastructure.repositories.address.address import (
    AlchemyAddressRepository,
)
from app.infrastructure.repositories.address.address_type import (
    AlchemyAddressTypeRepository,
)
from app.infrastructure.repositories.contact.email import (
    AlchemyEmailRepository,
)
from app.infrastructure.repositories.contact.phone import (
    AlchemyPhoneRepository,
)
from app.infrastructure.repositories.customer.customer import (
    AlchemyCustomerRepository,
)
from app.infrastructure.repositories.customer.customer_person import (
    AlchemyCustomerPersonRepository,
)
from app.infrastructure.repositories.lookup.legal_form import (
    AlchemyLegalFormRepository,
)
from app.infrastructure.repositories.lookup.phone_prefix import (
    AlchemyPhonePrefixRepository,
)
from app.infrastructure.repositories.lookup.title import (
    AlchemyTitleRepository,
)
from app.infrastructure.repositories.person.company import (
    AlchemyCompanyRepository,
)
from app.infrastructure.repositories.person.entrepreneur import (
    AlchemyEntrepreneurRepository,
)
from app.infrastructure.repositories.person.natural_person import (
    AlchemyNaturalPersonRepository,
)
from app.infrastructure.repositories.person.person import (
    AlchemyPersonRepository,
)
from app.infrastructure.repositories.person.person_address import (
    AlchemyPersonAddressRepository,
)
from app.infrastructure.repositories.person.person_title import (
    AlchemyPersonTitleRepository,
)
from app.infrastructure.services.time_provider import SystemTimeProvider

pytestmark = pytest.mark.usefixtures("authorized")

@pytest.fixture
def natural_person_in() -> NaturalPersonIn:
    return NaturalPersonIn(
        first_name="Jan",
        last_name="Novák",
        date_of_birth=date(1990, 1, 1),
        title_ids=[],
        phone_prefix_id=None,
        phone_number=None,
        email=None,
        addresses=[],
    )


@pytest.fixture
def entrepreneur_in() -> EntrepreneurIn:
    return EntrepreneurIn(
        name="Jan Novák",
        registration_number="12345679",
        vat_number=None,
        is_vat_payer=False,
        phone_prefix_id=None,
        phone_number=None,
        email=None,
        addresses=[],
    )


@pytest.fixture
def company_in(db, natural_person_in) -> CompanyIn:
    return CompanyIn(
        name="Novák s.r.o.",
        legal_form_id=AlchemyLegalFormRepository(db).get_by_code("s.r.o.").id,
        registration_number="12345679",
        vat_number=None,
        is_vat_payer=False,
        representative=natural_person_in,
        phone_prefix_id=None,
        phone_number=None,
        email=None,
        addresses=[],
    )


@pytest.fixture
def retrieve_person_addresses(db):
    return RetrievePersonAddresses(
        AlchemyPersonRepository(db),
        AlchemyPersonAddressRepository(db),
        AlchemyAddressTypeRepository(db),
        SystemTimeProvider(),
        RetrieveAddress(AlchemyAddressRepository(db)),
    )


@pytest.fixture
def assign_person_address(db, retrieve_person_addresses):
    return AssignPersonAddress(
        AlchemyPersonRepository(db),
        AlchemyPersonAddressRepository(db),
        AlchemyAddressRepository(db),
        AlchemyAddressTypeRepository(db),
        SystemTimeProvider(),
        retrieve_person_addresses,
    )


@pytest.fixture
def retrieve_phone(db):
    return RetrievePhone(
        AlchemyPhonePrefixRepository(db),
        AlchemyPhoneRepository(db),
    )


@pytest.fixture
def retrieve_email(db):
    return RetrieveEmail(AlchemyEmailRepository(db))


@pytest.fixture
def retrieve_natural_person(db, retrieve_person_addresses):
    return RetrieveNaturalPerson(
        AlchemyNaturalPersonRepository(db),
        AlchemyTitleRepository(db),
        AlchemyPersonTitleRepository(db),
        AlchemyPhoneRepository(db),
        AlchemyPhonePrefixRepository(db),
        AlchemyEmailRepository(db),
        SystemTimeProvider(),
        retrieve_person_addresses,
    )


@pytest.fixture
def retrieve_entrepreneur(db, retrieve_person_addresses):
    return RetrieveEntrepreneur(
        AlchemyEntrepreneurRepository(db),
        AlchemyPhoneRepository(db),
        AlchemyPhonePrefixRepository(db),
        AlchemyEmailRepository(db),
        retrieve_person_addresses,
    )


@pytest.fixture
def retrieve_company(db, retrieve_natural_person, retrieve_person_addresses):
    return RetrieveCompany(
        AlchemyCompanyRepository(db),
        AlchemyLegalFormRepository(db),
        AlchemyPhoneRepository(db),
        AlchemyPhonePrefixRepository(db),
        AlchemyEmailRepository(db),
        retrieve_natural_person,
        retrieve_person_addresses,
    )


@pytest.fixture
def retrieve_person(
    db,
    retrieve_natural_person,
    retrieve_entrepreneur,
    retrieve_company,
):
    return RetrievePerson(
        AlchemyPersonRepository(db),
        retrieve_natural_person,
        retrieve_entrepreneur,
        retrieve_company,
    )


@pytest.fixture
def add_natural_person(
    db,
    retrieve_phone,
    retrieve_email,
    retrieve_person,
    assign_person_address,
):
    return AddNaturalPerson(
        AlchemyPersonRepository(db),
        AlchemyNaturalPersonRepository(db),
        AlchemyTitleRepository(db),
        AlchemyPersonTitleRepository(db),
        SystemTimeProvider(),
        retrieve_phone,
        retrieve_email,
        retrieve_person,
        assign_person_address,
    )


@pytest.fixture
def add_entrepreneur(
    db,
    retrieve_phone,
    retrieve_email,
    retrieve_person,
    assign_person_address,
):
    return AddEntrepreneur(
        AlchemyPersonRepository(db),
        AlchemyEntrepreneurRepository(db),
        retrieve_phone,
        retrieve_email,
        retrieve_person,
        assign_person_address,
    )


@pytest.fixture
def add_company(
    db,
    retrieve_phone,
    retrieve_email,
    add_natural_person,
    retrieve_person,
    assign_person_address,
):
    return AddCompany(
        AlchemyPersonRepository(db),
        AlchemyCompanyRepository(db),
        AlchemyLegalFormRepository(db),
        retrieve_phone,
        retrieve_email,
        add_natural_person,
        retrieve_person,
        assign_person_address,
    )


@pytest.fixture
def change_natural_person(
    db,
    retrieve_phone,
    retrieve_email,
    retrieve_person,
    assign_person_address,
):
    return ChangeNaturalPerson(
        AlchemyPersonRepository(db),
        AlchemyNaturalPersonRepository(db),
        AlchemyTitleRepository(db),
        AlchemyPersonTitleRepository(db),
        SystemTimeProvider(),
        retrieve_phone,
        retrieve_email,
        retrieve_person,
        assign_person_address,
    )


@pytest.fixture
def change_entrepreneur(
    db,
    retrieve_phone,
    retrieve_email,
    retrieve_person,
    assign_person_address,
):
    return ChangeEntrepreneur(
        AlchemyPersonRepository(db),
        AlchemyEntrepreneurRepository(db),
        retrieve_phone,
        retrieve_email,
        retrieve_person,
        assign_person_address,
    )


@pytest.fixture
def change_company(
    db,
    retrieve_phone,
    retrieve_email,
    change_natural_person,
    retrieve_person,
    assign_person_address,
):
    return ChangeCompany(
        AlchemyPersonRepository(db),
        AlchemyCompanyRepository(db),
        AlchemyLegalFormRepository(db),
        retrieve_phone,
        retrieve_email,
        change_natural_person,
        retrieve_person,
        assign_person_address,
    )


@pytest.fixture
def add_customer_person(
    db,
    add_natural_person,
    add_entrepreneur,
    add_company,
):
    return AddCustomerPerson(
        AlchemyCustomerPersonRepository(db),
        RetrieveCustomer(AlchemyCustomerRepository(db)),
        add_natural_person,
        add_entrepreneur,
        add_company,
    )


@pytest.fixture
def change_customer_person(
    db,
    change_natural_person,
    change_entrepreneur,
    change_company,
):
    return ChangeCustomerPerson(
        AlchemyCustomerPersonRepository(db),
        RetrieveCustomer(AlchemyCustomerRepository(db)),
        change_natural_person,
        change_entrepreneur,
        change_company,
    )


@pytest.fixture
def retrieve_customer_person(db, retrieve_person):
    return RetrieveCustomerPerson(
        AlchemyCustomerPersonRepository(db),
        RetrieveCustomer(AlchemyCustomerRepository(db)),
        retrieve_person,
    )


def test_add_customer_natural_person(
    add_customer_person,
    natural_person_in,
    db,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()

    added_person = add_customer_person.execute(
        CustomerPersonIn(customer.id, natural_person_in)
    )

    assert added_person.person_type == "natural_person"
    assert added_person.natural_person.first_name == "Jan"
    assert added_person.natural_person.last_name == "Novák"


def test_add_customer_entrepreneur(add_customer_person, entrepreneur_in, db):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()

    added_person = add_customer_person.execute(
        CustomerPersonIn(customer.id, entrepreneur_in)
    )

    assert added_person.person_type == "entrepreneur"
    assert added_person.entrepreneur.name == "Jan Novák"
    assert added_person.entrepreneur.registration_number == "12345679"


def test_add_customer_company(add_customer_person, company_in, db):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()

    added_person = add_customer_person.execute(
        CustomerPersonIn(customer.id, company_in)
    )

    assert added_person.person_type == "company"
    assert added_person.company.name == "Novák s.r.o."
    assert added_person.company.legal_form_id == company_in.legal_form_id
    assert added_person.company.representative.first_name == "Jan"


def test_change_customer_natural_person(
    add_customer_person,
    change_customer_person,
    natural_person_in,
    db,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()
    added_person = add_customer_person.execute(
        CustomerPersonIn(customer.id, natural_person_in)
    )

    changed_person = change_customer_person.execute(
        CustomerPersonIn(
            customer.id,
            replace(natural_person_in, first_name="Petr"),
        )
    )

    assert changed_person.id == added_person.id
    assert changed_person.natural_person.first_name == "Petr"


def test_change_customer_entrepreneur(
    add_customer_person,
    change_customer_person,
    entrepreneur_in,
    db,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()
    added_person = add_customer_person.execute(
        CustomerPersonIn(customer.id, entrepreneur_in)
    )

    changed_person = change_customer_person.execute(
        CustomerPersonIn(
            customer.id,
            replace(entrepreneur_in, name="Petr Novák"),
        )
    )

    assert changed_person.id == added_person.id
    assert changed_person.entrepreneur.name == "Petr Novák"


def test_change_customer_company(
    add_customer_person,
    change_customer_person,
    company_in,
    db,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()
    added_person = add_customer_person.execute(
        CustomerPersonIn(customer.id, company_in)
    )

    changed_person = change_customer_person.execute(
        CustomerPersonIn(
            customer.id,
            replace(
                company_in,
                name="Svoboda s.r.o.",
                representative=replace(
                    company_in.representative,
                    first_name="Petr",
                ),
            ),
        )
    )

    assert changed_person.id == added_person.id
    assert changed_person.company.name == "Svoboda s.r.o."
    assert changed_person.company.representative.first_name == "Petr"


def test_retrieve_customer_natural_person(
    add_customer_person,
    retrieve_customer_person,
    natural_person_in,
    db,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()
    added_person = add_customer_person.execute(
        CustomerPersonIn(customer.id, natural_person_in)
    )

    retrieved_person = retrieve_customer_person.execute(customer.id)

    assert retrieved_person == added_person


def test_retrieve_customer_entrepreneur(
    add_customer_person,
    retrieve_customer_person,
    entrepreneur_in,
    db,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()
    added_person = add_customer_person.execute(
        CustomerPersonIn(customer.id, entrepreneur_in)
    )

    retrieved_person = retrieve_customer_person.execute(customer.id)

    assert retrieved_person == added_person


def test_retrieve_customer_company(
    add_customer_person,
    retrieve_customer_person,
    company_in,
    db,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()
    added_person = add_customer_person.execute(
        CustomerPersonIn(customer.id, company_in)
    )

    retrieved_person = retrieve_customer_person.execute(customer.id)

    assert retrieved_person == added_person


import pytest
from sqlalchemy.orm import Session

from app.application.use_cases.addresses.retrieve_address import (
    RetrieveAddress,
)
from app.application.use_cases.contacts.retrieve_email import RetrieveEmail
from app.application.use_cases.contacts.retrieve_phone import RetrievePhone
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


@pytest.fixture
def retrieve_person_addresses(db: Session) -> RetrievePersonAddresses:
    return RetrievePersonAddresses(
        AlchemyPersonRepository(db),
        AlchemyPersonAddressRepository(db),
        AlchemyAddressTypeRepository(db),
        SystemTimeProvider(),
        RetrieveAddress(AlchemyAddressRepository(db)),
    )


@pytest.fixture
def assign_person_address(
    db: Session,
    retrieve_person_addresses: RetrievePersonAddresses,
) -> AssignPersonAddress:
    return AssignPersonAddress(
        AlchemyPersonRepository(db),
        AlchemyPersonAddressRepository(db),
        AlchemyAddressRepository(db),
        AlchemyAddressTypeRepository(db),
        SystemTimeProvider(),
        retrieve_person_addresses,
    )


@pytest.fixture
def retrieve_natural_person(
    db: Session,
    retrieve_person_addresses: RetrievePersonAddresses,
) -> RetrieveNaturalPerson:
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
def retrieve_entrepreneur(
    db: Session,
    retrieve_person_addresses: RetrievePersonAddresses,
) -> RetrieveEntrepreneur:
    return RetrieveEntrepreneur(
        AlchemyEntrepreneurRepository(db),
        AlchemyPhoneRepository(db),
        AlchemyPhonePrefixRepository(db),
        AlchemyEmailRepository(db),
        retrieve_person_addresses,
    )


@pytest.fixture
def retrieve_company(
    db: Session,
    retrieve_natural_person: RetrieveNaturalPerson,
    retrieve_person_addresses: RetrievePersonAddresses,
) -> RetrieveCompany:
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
    db: Session,
    retrieve_natural_person: RetrieveNaturalPerson,
    retrieve_entrepreneur: RetrieveEntrepreneur,
    retrieve_company: RetrieveCompany,
) -> RetrievePerson:
    return RetrievePerson(
        AlchemyPersonRepository(db),
        retrieve_natural_person,
        retrieve_entrepreneur,
        retrieve_company,
    )


@pytest.fixture
def add_natural_person(
    db: Session,
    retrieve_phone: RetrievePhone,
    retrieve_email: RetrieveEmail,
    retrieve_person: RetrievePerson,
    assign_person_address: AssignPersonAddress,
) -> AddNaturalPerson:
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
    db: Session,
    retrieve_phone: RetrievePhone,
    retrieve_email: RetrieveEmail,
    retrieve_person: RetrievePerson,
    assign_person_address: AssignPersonAddress,
) -> AddEntrepreneur:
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
    db: Session,
    retrieve_phone: RetrievePhone,
    retrieve_email: RetrieveEmail,
    add_natural_person: AddNaturalPerson,
    retrieve_person: RetrievePerson,
    assign_person_address: AssignPersonAddress,
) -> AddCompany:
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
    db: Session,
    retrieve_phone: RetrievePhone,
    retrieve_email: RetrieveEmail,
    retrieve_person: RetrievePerson,
    assign_person_address: AssignPersonAddress,
) -> ChangeNaturalPerson:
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
    db: Session,
    retrieve_phone: RetrievePhone,
    retrieve_email: RetrieveEmail,
    retrieve_person: RetrievePerson,
    assign_person_address: AssignPersonAddress,
) -> ChangeEntrepreneur:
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
    db: Session,
    retrieve_phone: RetrievePhone,
    retrieve_email: RetrieveEmail,
    change_natural_person: ChangeNaturalPerson,
    retrieve_person: RetrievePerson,
    assign_person_address: AssignPersonAddress,
) -> ChangeCompany:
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

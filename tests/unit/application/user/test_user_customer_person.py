from dataclasses import replace
from datetime import date

import pytest
from sqlalchemy.orm import Session

from app.application.dto.customer.customer_person import CustomerPersonIn
from app.application.dto.person.company import CompanyIn
from app.application.dto.person.entrepreneur import EntrepreneurIn
from app.application.dto.person.natural_person import NaturalPersonIn
from app.application.dto.user.user_customer import UserCustomerIn
from app.application.dto.user.user_customer_person import UserCustomerPersonIn
from app.application.use_cases.customers.add_customer_person import (
    AddCustomerPerson,
)
from app.application.use_cases.customers.change_customer_person import (
    ChangeCustomerPerson,
)
from app.application.use_cases.customers.create_customer import CreateCustomer
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.customers.retrieve_customer_person import (
    RetrieveCustomerPerson,
)
from app.application.use_cases.users.add_user_customer_person import (
    AddUserCustomerPerson,
)
from app.application.use_cases.users.change_user_customer_person import (
    ChangeUserCustomerPerson,
)
from app.application.use_cases.users.create_user_customer import (
    CreateUserCustomer,
)
from app.application.use_cases.users.retrieve_user_customer_person import (
    RetrieveUserCustomerPerson,
)
from app.infrastructure.repositories.customer.customer import (
    AlchemyCustomerRepository,
)
from app.infrastructure.repositories.lookup.legal_form import (
    AlchemyLegalFormRepository,
)
from app.infrastructure.repositories.user.user_customer import (
    AlchemyUserCustomerRepository,
)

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
def company_in(db: Session, natural_person_in: NaturalPersonIn) -> CompanyIn:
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
def add_user_customer_person(
    db: Session,
    add_customer_person: AddCustomerPerson,
) -> AddUserCustomerPerson:
    return AddUserCustomerPerson(
        AlchemyUserCustomerRepository(db),
        add_customer_person,
    )


@pytest.fixture
def change_user_customer_person(
    db: Session,
    change_customer_person: ChangeCustomerPerson,
) -> ChangeUserCustomerPerson:
    return ChangeUserCustomerPerson(
        AlchemyUserCustomerRepository(db),
        change_customer_person,
    )


@pytest.fixture
def retrieve_user_customer_person(
    db: Session,
    retrieve_customer_person: RetrieveCustomerPerson,
) -> RetrieveUserCustomerPerson:
    return RetrieveUserCustomerPerson(
        AlchemyUserCustomerRepository(db),
        retrieve_customer_person,
    )


def test_add_user_customer_natural_person(
    add_user_customer_person: AddUserCustomerPerson,
    natural_person_in: NaturalPersonIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)

    added_person = add_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(customer.id, natural_person_in),
        )
    )

    assert added_person.person_type == "natural_person"
    assert added_person.natural_person.first_name == "Jan"
    assert added_person.natural_person.last_name == "Novák"


def test_add_user_customer_entrepreneur(
    add_user_customer_person: AddUserCustomerPerson,
    entrepreneur_in: EntrepreneurIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)

    added_person = add_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(customer.id, entrepreneur_in),
        )
    )

    assert added_person.person_type == "entrepreneur"
    assert added_person.entrepreneur.name == "Jan Novák"
    assert added_person.entrepreneur.registration_number == "12345679"


def test_add_user_customer_company(
    add_user_customer_person: AddUserCustomerPerson,
    company_in: CompanyIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)

    added_person = add_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(customer.id, company_in),
        )
    )

    assert added_person.person_type == "company"
    assert added_person.company.name == "Novák s.r.o."
    assert added_person.company.legal_form_id == company_in.legal_form_id
    assert added_person.company.representative.first_name == "Jan"


def test_change_user_customer_natural_person(
    add_user_customer_person: AddUserCustomerPerson,
    change_user_customer_person: ChangeUserCustomerPerson,
    natural_person_in: NaturalPersonIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)
    added_person = add_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(customer.id, natural_person_in),
        )
    )

    changed_person = change_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(
                customer.id,
                replace(natural_person_in, first_name="Petr"),
            ),
        )
    )

    assert changed_person.id == added_person.id
    assert changed_person.natural_person.first_name == "Petr"


def test_change_user_customer_entrepreneur(
    add_user_customer_person: AddUserCustomerPerson,
    change_user_customer_person: ChangeUserCustomerPerson,
    entrepreneur_in: EntrepreneurIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)
    added_person = add_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(customer.id, entrepreneur_in),
        )
    )

    changed_person = change_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(
                customer.id,
                replace(entrepreneur_in, name="Petr Novák"),
            ),
        )
    )

    assert changed_person.id == added_person.id
    assert changed_person.entrepreneur.name == "Petr Novák"


def test_change_user_customer_company(
    add_user_customer_person: AddUserCustomerPerson,
    change_user_customer_person: ChangeUserCustomerPerson,
    company_in: CompanyIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)
    added_person = add_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(customer.id, company_in),
        )
    )

    changed_person = change_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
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
            ),
        )
    )

    assert changed_person.id == added_person.id
    assert changed_person.company.name == "Svoboda s.r.o."
    assert changed_person.company.representative.first_name == "Petr"


def test_retrieve_user_customer_natural_person(
    add_user_customer_person: AddUserCustomerPerson,
    retrieve_user_customer_person: RetrieveUserCustomerPerson,
    natural_person_in: NaturalPersonIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)
    added_person = add_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(customer.id, natural_person_in),
        )
    )

    retrieved_person = retrieve_user_customer_person.execute(
        UserCustomerIn(signed_in_user_id, customer.id)
    )

    assert retrieved_person == added_person


def test_retrieve_user_customer_entrepreneur(
    add_user_customer_person: AddUserCustomerPerson,
    retrieve_user_customer_person: RetrieveUserCustomerPerson,
    entrepreneur_in: EntrepreneurIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)
    added_person = add_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(customer.id, entrepreneur_in),
        )
    )

    retrieved_person = retrieve_user_customer_person.execute(
        UserCustomerIn(signed_in_user_id, customer.id)
    )

    assert retrieved_person == added_person


def test_retrieve_user_customer_company(
    add_user_customer_person: AddUserCustomerPerson,
    retrieve_user_customer_person: RetrieveUserCustomerPerson,
    company_in: CompanyIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)
    added_person = add_user_customer_person.execute(
        UserCustomerPersonIn(
            signed_in_user_id,
            CustomerPersonIn(customer.id, company_in),
        )
    )

    retrieved_person = retrieve_user_customer_person.execute(
        UserCustomerIn(signed_in_user_id, customer.id)
    )

    assert retrieved_person == added_person

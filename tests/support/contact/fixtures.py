import pytest
from sqlalchemy.orm import Session

from app.application.use_cases.contacts.retrieve_email import RetrieveEmail
from app.application.use_cases.contacts.retrieve_phone import RetrievePhone
from app.infrastructure.repositories.contact.email import (
    AlchemyEmailRepository,
)
from app.infrastructure.repositories.contact.phone import (
    AlchemyPhoneRepository,
)
from app.infrastructure.repositories.lookup.phone_prefix import (
    AlchemyPhonePrefixRepository,
)


@pytest.fixture
def retrieve_phone(db: Session) -> RetrievePhone:
    return RetrievePhone(
        AlchemyPhonePrefixRepository(db),
        AlchemyPhoneRepository(db),
    )


@pytest.fixture
def retrieve_email(db: Session) -> RetrieveEmail:
    return RetrieveEmail(AlchemyEmailRepository(db))

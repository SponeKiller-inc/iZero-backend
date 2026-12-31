from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.use_cases.lookup.retrieve_currencies import (
    RetrieveCurrencies,
)
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.lookup.currency import (
    AlchemyCurrencyRepository,
)


def get_retrieve_currencies(
    db: Session = Depends(get_db),
) -> RetrieveCurrencies:
    return RetrieveCurrencies(AlchemyCurrencyRepository(db))

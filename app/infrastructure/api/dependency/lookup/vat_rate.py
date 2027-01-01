from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.use_cases.lookup.retrieve_vat_rates import RetrieveVatRates
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.lookup.vat_rate import (
    AlchemyVatRateRepository,
)


def get_retrieve_vat_rates(db: Session = Depends(get_db)) -> RetrieveVatRates:
    return RetrieveVatRates(AlchemyVatRateRepository(db))

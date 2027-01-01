from fastapi import APIRouter, Depends, status

from app.application.use_cases.lookup.retrieve_currencies import (
    RetrieveCurrencies,
)
from app.infrastructure.api.dependency.lookup.currency import (
    get_retrieve_currencies,
)
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.lookup.currency import CurrencySchemaOut

router = APIRouter(tags=["currency"])


@router.get(
    "/currencies",
    response_model=ResponseContainer[list[CurrencySchemaOut]],
    status_code=status.HTTP_200_OK,
)
async def get_currencies(
    retrieve_currencies: RetrieveCurrencies = Depends(get_retrieve_currencies),
):
    currencies = retrieve_currencies.execute()

    return ResponseContainer(
        data=[
            CurrencySchemaOut.model_validate(currency)
            for currency in currencies
        ]
    )

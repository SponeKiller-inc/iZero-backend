from fastapi import APIRouter, Depends, status

from app.application.use_cases.lookup.retrieve_currencies import (
    RetrieveCurrencies,
)
from app.infrastructure.api.dependency.lookup.currency import (
    get_retrieve_currencies,
)
from app.infrastructure.api.schemas.base import ResponseContainer

router = APIRouter(tags=["currency"])


@router.get(
    "/currencies",
    response_model=ResponseContainer[list[str]],
    status_code=status.HTTP_200_OK,
)
async def get_currencies(
    retrieve_currencies: RetrieveCurrencies = Depends(get_retrieve_currencies),
):
    currencies = retrieve_currencies.execute()

    return ResponseContainer(data=[currency.code for currency in currencies])

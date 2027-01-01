from fastapi import APIRouter, Depends, status

from app.application.use_cases.lookup.retrieve_vat_rates import RetrieveVatRates
from app.infrastructure.api.dependency.lookup.vat_rate import (
    get_retrieve_vat_rates,
)
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.lookup.vat_rate import VatRateSchemaOut

router = APIRouter(tags=["vat-rate"])


@router.get(
    "/vat-rates",
    response_model=ResponseContainer[list[VatRateSchemaOut]],
    status_code=status.HTTP_200_OK,
)
async def get_vat_rates(
    retrieve_vat_rates: RetrieveVatRates = Depends(get_retrieve_vat_rates),
):
    vat_rates = retrieve_vat_rates.execute()

    return ResponseContainer(
        data=[
            VatRateSchemaOut.model_validate(vat_rate)
            for vat_rate in vat_rates
        ]
    )

from fastapi import APIRouter, Depends, status

from app.application.use_cases.customers.create_customer import (
    CreateCustomer,
)
from app.infrastructure.api.dependency.customer.customer import (
    get_create_customer,
)
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.customer.customer import (
    CustomerSchemaOut,
)

router = APIRouter(tags=["customer"])


@router.post(
    "/",
    response_model=ResponseContainer[CustomerSchemaOut],
    status_code=status.HTTP_201_CREATED,
)
async def create_customer(
    create_customer: CreateCustomer = Depends(get_create_customer),
):
    customer = create_customer.execute()

    return ResponseContainer(data=customer)

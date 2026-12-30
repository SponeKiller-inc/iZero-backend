from fastapi import APIRouter, Depends, status

from app.application.dto.user.user_customer import UserCustomerIn
from app.application.use_cases.users.create_user_customer import (
    CreateUserCustomer,
)
from app.application.use_cases.users.delete_user_customer import (
    DeleteUserCustomer,
)
from app.application.use_cases.users.retrieve_user_customers import (
    RetrieveUserCustomers,
)
from app.infrastructure.api.dependency.user.customers.customer import (
    get_create_user_customer,
    get_delete_user_customer,
    get_retrieve_user_customers,
)
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.user.customers.customer import (
    UserCustomerSchemaOut,
)

router = APIRouter()


@router.post(
    "/customers",
    response_model=ResponseContainer[UserCustomerSchemaOut],
    status_code=status.HTTP_201_CREATED,
)
async def create_user_customer(
    user_id: int,
    create_user_customer: CreateUserCustomer = Depends(
        get_create_user_customer
    ),
):
    customer = create_user_customer.execute(user_id)

    return ResponseContainer(data=customer)


@router.get(
    "/customers",
    response_model=ResponseContainer[list[UserCustomerSchemaOut]],
    status_code=status.HTTP_200_OK,
)
async def get_user_customers(
    user_id: int,
    retrieve_user_customers: RetrieveUserCustomers = Depends(
        get_retrieve_user_customers
    ),
):
    customers = retrieve_user_customers.execute(user_id)

    return ResponseContainer(data=customers)


@router.delete(
    "/customers/{customer_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_user_customer(
    user_id: int,
    customer_id: int,
    delete_user_customer: DeleteUserCustomer = Depends(
        get_delete_user_customer
    ),
):
    dto = UserCustomerIn(user_id=user_id, customer_id=customer_id)

    delete_user_customer.execute(dto)

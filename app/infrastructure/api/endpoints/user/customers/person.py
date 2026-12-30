from fastapi import APIRouter, Depends, status

from app.application.dto.customer.customer_person import CustomerPersonIn
from app.application.dto.person.company import CompanyIn
from app.application.dto.person.entrepreneur import EntrepreneurIn
from app.application.dto.person.natural_person import NaturalPersonIn
from app.application.dto.person.person_address import AddressIn
from app.application.dto.user.user_customer import UserCustomerIn
from app.application.dto.user.user_customer_person import UserCustomerPersonIn
from app.application.use_cases.users.add_user_customer_person import (
    AddUserCustomerPerson,
)
from app.application.use_cases.users.change_user_customer_person import (
    ChangeUserCustomerPerson,
)
from app.application.use_cases.users.retrieve_user_customer_person import (
    RetrieveUserCustomerPerson,
)
from app.infrastructure.api.dependency.user.customers.person import (
    get_add_user_customer_person,
    get_change_user_customer_person,
    get_retrieve_user_customer_person,
)
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.person.company import CompanySchemaIn
from app.infrastructure.api.schemas.person.entrepreneur import (
    EntrepreneurSchemaIn,
)
from app.infrastructure.api.schemas.person.natural_person import (
    NaturalPersonSchemaIn,
)
from app.infrastructure.api.schemas.user.customers.person import (
    UserCustomerPersonSchemaIn,
    UserCustomerPersonSchemaOut,
)

router = APIRouter(tags=["user-customer-person"])


@router.get(
    "/customers/{customer_id}/person",
    response_model=ResponseContainer[UserCustomerPersonSchemaOut],
    status_code=status.HTTP_200_OK,
)
async def get_user_customer_person(
    user_id: int,
    customer_id: int,
    retrieve_user_customer_person: RetrieveUserCustomerPerson = Depends(
        get_retrieve_user_customer_person
    ),
):
    person = retrieve_user_customer_person.execute(
        UserCustomerIn(user_id=user_id, customer_id=customer_id)
    )

    return ResponseContainer(data=person)


@router.post(
    "/customers/{customer_id}/person",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def add_user_customer_person(
    user_id: int,
    customer_id: int,
    person: UserCustomerPersonSchemaIn,
    add_user_customer_person: AddUserCustomerPerson = Depends(
        get_add_user_customer_person
    ),
):
    details = person.person
    addresses = [
        AddressIn(
            address_id=address.address_id,
            address_type_id=address.address_type_id,
        )
        for address in details.addresses
    ]

    match details:
        case NaturalPersonSchemaIn():
            person_dto = NaturalPersonIn(
                first_name=details.first_name,
                last_name=details.last_name,
                date_of_birth=details.date_of_birth,
                title_ids=details.title_ids,
                phone_prefix_id=details.phone_prefix_id,
                phone_number=details.phone_number,
                email=details.email,
                addresses=addresses,
            )
        case EntrepreneurSchemaIn():
            person_dto = EntrepreneurIn(
                name=details.name,
                registration_number=details.registration_number,
                vat_number=details.vat_number,
                is_vat_payer=details.is_vat_payer,
                phone_prefix_id=details.phone_prefix_id,
                phone_number=details.phone_number,
                email=details.email,
                addresses=addresses,
            )
        case CompanySchemaIn():
            representative = details.representative
            person_dto = CompanyIn(
                name=details.name,
                legal_form_id=details.legal_form_id,
                registration_number=details.registration_number,
                vat_number=details.vat_number,
                is_vat_payer=details.is_vat_payer,
                representative=NaturalPersonIn(
                    first_name=representative.first_name,
                    last_name=representative.last_name,
                    date_of_birth=representative.date_of_birth,
                    title_ids=representative.title_ids,
                    phone_prefix_id=representative.phone_prefix_id,
                    phone_number=representative.phone_number,
                    email=representative.email,
                    addresses=[
                        AddressIn(
                            address_id=address.address_id,
                            address_type_id=address.address_type_id,
                        )
                        for address in representative.addresses
                    ],
                ),
                phone_prefix_id=details.phone_prefix_id,
                phone_number=details.phone_number,
                email=details.email,
                addresses=addresses,
            )

    dto = UserCustomerPersonIn(
        user_id=user_id,
        customer_person=CustomerPersonIn(
            customer_id=customer_id,
            person=person_dto,
        ),
    )

    add_user_customer_person.execute(dto)


@router.put(
    "/customers/{customer_id}/person",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def change_user_customer_person(
    user_id: int,
    customer_id: int,
    person: UserCustomerPersonSchemaIn,
    change_user_customer_person: ChangeUserCustomerPerson = Depends(
        get_change_user_customer_person
    ),
):
    details = person.person
    addresses = [
        AddressIn(
            address_id=address.address_id,
            address_type_id=address.address_type_id,
        )
        for address in details.addresses
    ]

    match details:
        case NaturalPersonSchemaIn():
            person_dto = NaturalPersonIn(
                first_name=details.first_name,
                last_name=details.last_name,
                date_of_birth=details.date_of_birth,
                title_ids=details.title_ids,
                phone_prefix_id=details.phone_prefix_id,
                phone_number=details.phone_number,
                email=details.email,
                addresses=addresses,
            )
        case EntrepreneurSchemaIn():
            person_dto = EntrepreneurIn(
                name=details.name,
                registration_number=details.registration_number,
                vat_number=details.vat_number,
                is_vat_payer=details.is_vat_payer,
                phone_prefix_id=details.phone_prefix_id,
                phone_number=details.phone_number,
                email=details.email,
                addresses=addresses,
            )
        case CompanySchemaIn():
            representative = details.representative
            person_dto = CompanyIn(
                name=details.name,
                legal_form_id=details.legal_form_id,
                registration_number=details.registration_number,
                vat_number=details.vat_number,
                is_vat_payer=details.is_vat_payer,
                representative=NaturalPersonIn(
                    first_name=representative.first_name,
                    last_name=representative.last_name,
                    date_of_birth=representative.date_of_birth,
                    title_ids=representative.title_ids,
                    phone_prefix_id=representative.phone_prefix_id,
                    phone_number=representative.phone_number,
                    email=representative.email,
                    addresses=[
                        AddressIn(
                            address_id=address.address_id,
                            address_type_id=address.address_type_id,
                        )
                        for address in representative.addresses
                    ],
                ),
                phone_prefix_id=details.phone_prefix_id,
                phone_number=details.phone_number,
                email=details.email,
                addresses=addresses,
            )

    dto = UserCustomerPersonIn(
        user_id=user_id,
        customer_person=CustomerPersonIn(
            customer_id=customer_id,
            person=person_dto,
        ),
    )

    change_user_customer_person.execute(dto)

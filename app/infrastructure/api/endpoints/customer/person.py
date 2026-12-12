from fastapi import APIRouter, Depends, status

from app.application.dto.customer.customer_person import CustomerPersonIn
from app.application.dto.person.company import CompanyIn
from app.application.dto.person.entrepreneur import EntrepreneurIn
from app.application.dto.person.natural_person import NaturalPersonIn
from app.application.dto.person.person_address import AddressIn
from app.application.use_cases.customers.add_customer_person import (
    AddCustomerPerson,
)
from app.application.use_cases.customers.change_customer_person import (
    ChangeCustomerPerson,
)
from app.application.use_cases.customers.retrieve_customer_person import (
    RetrieveCustomerPerson,
)
from app.infrastructure.api.dependency.customer.person import (
    get_add_customer_person,
    get_change_customer_person,
    get_retrieve_customer_person,
)
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.customer.customer_person import (
    CustomerPersonSchemaIn,
    CustomerPersonSchemaOut,
)
from app.infrastructure.api.schemas.person.company import CompanySchemaIn
from app.infrastructure.api.schemas.person.entrepreneur import (
    EntrepreneurSchemaIn,
)
from app.infrastructure.api.schemas.person.natural_person import (
    NaturalPersonSchemaIn,
)

router = APIRouter(tags=["customer-person"])


@router.get(
    "/{customer_id}/person",
    response_model=ResponseContainer[CustomerPersonSchemaOut],
    status_code=status.HTTP_200_OK,
)
async def get_customer_person(
    customer_id: int,
    retrieve_customer_person: RetrieveCustomerPerson = Depends(
        get_retrieve_customer_person
    ),
):
    person = retrieve_customer_person.execute(customer_id)

    return ResponseContainer(data=person)


@router.post(
    "/{customer_id}/person",
    response_model=ResponseContainer[CustomerPersonSchemaOut],
    status_code=status.HTTP_201_CREATED,
)
async def add_customer_person(
    customer_id: int,
    person: CustomerPersonSchemaIn,
    add_customer_person: AddCustomerPerson = Depends(
        get_add_customer_person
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

    dto = CustomerPersonIn(
        customer_id=customer_id,
        person=person_dto,
    )

    added = add_customer_person.execute(dto)

    return ResponseContainer(data=added)


@router.put(
    "/{customer_id}/person",
    response_model=ResponseContainer[CustomerPersonSchemaOut],
    status_code=status.HTTP_200_OK,
)
async def change_customer_person(
    customer_id: int,
    person: CustomerPersonSchemaIn,
    change_customer_person: ChangeCustomerPerson = Depends(
        get_change_customer_person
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

    dto = CustomerPersonIn(
        customer_id=customer_id,
        person=person_dto,
    )

    changed = change_customer_person.execute(dto)

    return ResponseContainer(data=changed)

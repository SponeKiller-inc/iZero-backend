from app.application.constants.use_case import UseCase
from app.application.dto.invoice.invoice import (
    InvoicePartyOut,
    PartyAddressOut,
)
from app.application.dto.person.person import PersonOut
from app.application.security.authorize import authorize
from app.domain.addresses.constants.address_type import (
    ADDRESS_TYPE_PERMANENT_TYPE,
)
from app.domain.addresses.repositories.country import CountryRepository
from app.domain.shared.constants.entity_type import EntityType


class BuildInvoiceParty:
    """
    Turns a person into an invoice party. Supplier and buyer have identical
    fields, so both are filled here.
    """

    def __init__(self, country_repository: CountryRepository) -> None:
        """
        Initialize use-case

        Args:
            country_repository: Country repository
        """
        self.country_repository = country_repository

    @authorize(EntityType.INVOICES, UseCase.INVOICES_BUILD_PARTY)
    def execute(self, person: PersonOut) -> InvoicePartyOut:
        """
        Build the invoice party from the person's details and permanent address

        Args:
            person: Person with the details of its type

        Returns:
            The invoice party
        """
        if person.natural_person is not None:
            details = person.natural_person
            name = details.full_name
            registration_number = None
            vat_number = None
        else:
            details = person.entrepreneur or person.company
            name = details.name
            registration_number = details.registration_number
            vat_number = details.vat_number

        address = next(
            person_address.address
            for person_address in details.addresses
            if person_address.address_type == ADDRESS_TYPE_PERMANENT_TYPE
        )
        country = self.country_repository.get(address.country_id)

        return InvoicePartyOut(
            name=name,
            registration_number=registration_number,
            vat_number=vat_number,
            address=PartyAddressOut(
                street=address.full_street,
                city=address.city,
                postal_code=address.postal_code,
                country=country.name,
            ),
        )

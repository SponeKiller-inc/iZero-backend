from app.domain.addresses.entities.address import Address


def test_full_street():
    address = Address(
        id=None,
        external_id=1,
        building_number="12",
        district=None,
        city="Praha",
        postal_code="11000",
        country_id=1,
        street="Dlouhá",
        orientation_number="3",
        orientation_number_letter="a",
    )

    assert address.full_street == "Dlouhá 12/3a"

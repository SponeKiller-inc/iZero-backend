from app.domain.persons.services.full_name import full_name


def test_full_name():
    name = full_name("Jan", "Novák", ["Ing."], ["Ph.D."])

    assert name == "Ing. Jan Novák, Ph.D."

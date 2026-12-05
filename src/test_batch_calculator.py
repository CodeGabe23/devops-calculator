from batch_calculator import process_calculation


def test_process_calculation():
    assert process_calculation("ADD", "5", "5") == ("OK", 10, "")

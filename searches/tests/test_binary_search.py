from searches.binary_search import binary_search


def test_first_of_consecutive_duplicates():
    assert binary_search([1, 2, 2, 2, 3], 2) == 1


def test_all_elements_identical():
    assert binary_search([2, 2, 2, 2, 2], 2) == 0


def test_duplicates_at_left_boundary():
    assert binary_search([1, 1, 2, 3], 1) == 0


def test_not_found_with_duplicates_present():
    assert binary_search([1, 2, 2, 3], 4) == -1


def test_unique_values_unaffected():
    assert binary_search([0, 5, 7, 10, 15], 7) == 2

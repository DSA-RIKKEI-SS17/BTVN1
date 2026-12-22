from flash_sale import insert_sorted


def test_empty_board():
    board = []
    pos = insert_sorted(board, 59)
    assert pos == 0
    assert board == [59]


def test_insert_cheapest():
    board = [49, 79, 89, 99, 99, 99, 149]
    pos = insert_sorted(board, 29)
    assert pos == 0
    assert board == [29, 49, 79, 89, 99, 99, 99, 149]


def test_insert_most_expensive():
    board = [29, 49, 79, 89, 99, 99, 99, 149]
    pos = insert_sorted(board, 199)
    assert pos == 8
    assert board == [29, 49, 79, 89, 99, 99, 99, 149, 199]


def test_insert_duplicate_after_existing():
    board = [49, 79, 89, 99, 99, 149]
    pos = insert_sorted(board, 99)
    assert pos == 5
    assert board == [49, 79, 89, 99, 99, 99, 149]


def test_insert_middle():
    board = [49, 79, 99, 99, 149]
    pos = insert_sorted(board, 89)
    assert pos == 2
    assert board == [49, 79, 89, 99, 99, 149]

import pytest

from rules import can_create, order_status

# can_create(people, total_sar)  ->  True or False
LIMIT_CASES = [
    (3, 150, True),  # example: normal order
    (2, 100, True),  # TC1: edge, exactly the minimum total
    (2, 99, False),  # TC2: just past the edge, 1 riyal too low
]

# order_status(total_sar)  ->  "ready" or "on_hold"
SPECIAL_CASES = [
    (150, "ready"),  # example: total well above the minimum
    (99, "on_hold"),  # TC3: just before the rule, below 100
    (100, "ready"),  # TC4: exactly at the rule
]
 

# Don't change anything below this line.


@pytest.mark.parametrize("people, total_sar, expected", LIMIT_CASES)
def test_limits(people: int, total_sar: int, expected: bool) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = can_create(people, total_sar)
    # Assert
    assert result is expected


@pytest.mark.parametrize("total_sar, expected", SPECIAL_CASES)
def test_special_rule(total_sar: int, expected: str) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = order_status(total_sar)
    # Assert
    assert result == expected

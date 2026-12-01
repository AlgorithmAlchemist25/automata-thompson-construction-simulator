import pytest

from regex_parser import infix_to_postfix
from simulator import simulate_string
from thompson import ThompsonNFA


def construct(regex):
    postfix = infix_to_postfix(regex)
    nfa = ThompsonNFA().build(postfix)
    return postfix, nfa


@pytest.mark.parametrize(
    ("regex", "input_string", "accepted"),
    [
        ("a", "a", True),
        ("a", "", False),
        ("a*", "", True),
        ("a*", "aaa", True),
        ("ab", "ab", True),
        ("ab", "a", False),
        ("(a|b)*abb", "abb", True),
        ("(a|b)*abb", "babb", True),
        ("(a|b)*abb", "aba", False),
        ("ε", "", True),
        ("ε", "a", False),
    ],
)
def test_thompson_construction_acceptance(regex, input_string, accepted):
    _, nfa = construct(regex)
    assert simulate_string(nfa, input_string)["accepted"] is accepted


@pytest.mark.parametrize(
    "regex",
    [
        "",
        " ",
        "a|",
        "|a",
        "(a",
        "a)",
        "()",
        "a**",
        "(a)**",
        "*a",
    ],
)
def test_invalid_regular_expressions_are_rejected(regex):
    with pytest.raises(ValueError):
        infix_to_postfix(regex)

import pytest

from policy_practice.claims import certainty
from policy_practice.claims.certainty import analyze


@pytest.mark.parametrize("sentence, expected", [
    ("We do not share your personal information with third parties.", "definite"),
    ("We will never sell your data to advertisers.", "definite"),
    ("We share your information with our advertising partners.", "definite"),
    ("We may share your data with partners.", "hedged"),
    ("From time to time, we share contact details with sponsors.", "hedged"),
    ("Your data could be disclosed to service providers.", "hedged"),
    ("We may share information with trusted partners.", "vague"),          # vague beats hedged
    ("We share certain information with selected third parties.", "vague"),
    ("We use your data for various purposes.", "vague"),
])
def test_certainty_levels(sentence, expected):
    assert certainty.certainty(sentence) == expected


@pytest.mark.parametrize("sentence", [
    "Advertisers cannot access your account details.",
    "Third parties may not use your information for their own marketing.",
    "We can't sell your information.",
    "We won't share your email address.",
])
def test_negated_modal_is_not_a_hedge(sentence):
    assert certainty.certainty(sentence) == "definite"


def test_user_choice_is_not_a_hedge():
    assert certainty.certainty("You may opt out of interest-based advertising at any time.") == "definite"


@pytest.mark.parametrize("sentence, expected", [
    ("We do not share your information with third parties except as described below.", True),
    ("We will not sell your data unless required by law.", True),
    ("We do not share personally identifiable information with advertisers.", True),   # narrow scope
    ("We never share your data with third parties without your consent.", True),
    ("We do not share your information with third parties.", False),
    ("We do not sell your data.", False),
])
def test_exceptions(sentence, expected):
    assert certainty.has_exception(sentence) is expected


def test_cues_explain_the_decision():
    r = analyze("We may share certain information with advertisers, except where you opt out.")
    assert r.certainty == "vague" and r.has_exception
    assert r.cues["hedge"] == ["may"] and r.cues["vague"] == ["certain information"]
    assert r.cues["exception"] == ["except"]

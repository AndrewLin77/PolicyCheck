import pytest
from policy_practice.claims import certainty


@pytest.mark.skip(reason="not implemented yet")
def test_hedged():
    assert certainty.certainty("We may share your data with partners.") == "hedged"

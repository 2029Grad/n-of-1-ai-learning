
import pytest
from src.ballot import ballot

@pytest.mark.parametrize(
    "effect, p_pos, expected_magnitude, expected_certainty, expected_winner, expected_recommendation",
    [
        (0.004, 0.97, "tiny", "strong", "A", "the effect appears real but small"),
        (0.012, 0.97, "small", "strong", "A", "the effect appears real but small"),
        (0.030, 0.97, "moderate", "strong", "A", "switch to A"),
        (0.060, 0.97, "large", "strong", "A", "switch to A"),
        (0.030, 0.85, "moderate", "moderate", "A", "switch to A"),
        (-0.030, 0.30, "moderate", "weak", "B", "collect 2 more blocks"),
    ],
)

def test_ballot_labels_and_recommendation(effect, p_pos, expected_magnitude, expected_certainty,expected_winner, expected_recommendation):
    result = ballot(effect, 0.005, p_pos, "A", "B")
    assert f"{expected_winner} came out ahead" in result
    assert f"{expected_magnitude} size" in result
    assert f"{expected_certainty} certainty" in result
    assert expected_recommendation in result
    assert "Probability is approximate." in result
    assert "posterior" not in result.lower()
    assert "logit" not in result.lower()
    assert "credible" not in result.lower()

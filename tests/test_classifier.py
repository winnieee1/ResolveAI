
import pytest
from ml.classifier import predict_category


@pytest.mark.parametrize(
    "description, expected_category",
    [
        (
            "My WiFi connection is not working",
            "Network"
        ),
        (
            "My laptop screen is broken",
            "Hardware"
        ),
        (
            "The application keeps crashing",
            "Software"
        ),
        (
            "I cannot log into my account",
            "Account"
        ),
    ]
)
def test_category_classification(
    description,
    expected_category
):
    predicted_category, confidence = predict_category(
        description
    )

    assert predicted_category == expected_category
    assert 0 <= confidence <= 1

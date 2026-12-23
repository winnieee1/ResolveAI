
import pytest
from ml.classifier import predict_priority


@pytest.mark.parametrize(
    "description, expected_priority",
    [
        ("The server is down", "High"),
        ("There is a security breach", "High"),
        ("We are experiencing data loss", "High"),

        ("My internet connection is slow", "Medium"),
        ("The application keeps crashing", "Medium"),
        ("I am unable to connect to WiFi", "Medium"),

        ("I need help changing my username", "Low"),
        ("I would like to request software information", "Low"),
    ]
)
def test_priority_prediction(
    description,
    expected_priority
):
    result = predict_priority(description)

    assert result == expected_priority

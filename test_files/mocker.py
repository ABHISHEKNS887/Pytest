import pytest
from pyfiles.mocker import get_weather

def test_get_weather(mocker):
    # Mocker request.get
    mock_get = mocker.patch("pyfiles.mocker.requests.get")
    
    # Set return rules
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {"temperature": 25, "condition": "Sunny"}
    
    # Call the function
    result = get_weather("New York")
    
    # Assert the result
    assert result == {"temperature": 25, "condition": "Sunny"}
    mock_get.assert_called_once_with("https://api.weather.com/v1/New York")
    
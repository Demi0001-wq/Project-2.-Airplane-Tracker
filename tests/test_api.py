import pytest
from unittest.mock import patch, MagicMock
from src.aeroplane_api import AeroplaneAPI

@patch('requests.get')
def test_get_coordinates(mock_get):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = [{"boundingbox": ["0", "1", "2", "3"]}]
    mock_get.return_value = mock_response
    
    api = AeroplaneAPI()
    coords = api.get_coordinates("Spain")
    assert coords == ["0", "1", "2", "3"]

@patch('requests.get')
def test_get_aeroplanes_api(mock_get):
    # Mock for Nominatim
    mock_nom = MagicMock()
    mock_nom.status_code = 200
    mock_nom.json.return_value = [{"boundingbox": ["0", "1", "2", "3"]}]
    
    # Mock for OpenSky
    mock_os = MagicMock()
    mock_os.status_code = 200
    mock_os.json.return_value = {
        "states": [
            ["icao1", "CALL1", "Spain", 0, 0, 0, 0, 0, False, 250.0, 0, 0, None, 10000.0]
        ]
    }
    
    mock_get.side_effect = [mock_nom, mock_nom, mock_os] # connect calls nom once, get_coords calls once, then opensky
    # Wait, connect() is called inside get_aeroplanes. connect() calls nom.
    # get_coordinates() calls nom.
    # So sequence: 1. get_coordinates (nom), 2. connect (nom), 3. opensky
    
    api = AeroplaneAPI()
    planes = api.get_aeroplanes("Spain")
    
    assert len(planes) == 1
    assert planes[0]["icao24"] == "icao1"
    assert planes[0]["geo_altitude"] == 10000.0

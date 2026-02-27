import requests
from src.api_abc import APIAbstract

class AeroplaneAPI(APIAbstract):
    """Class for working with Nominatim and OpenSky APIs."""

    def __init__(self):
        self.__base_url_nominatim = "https://nominatim.openstreetmap.org/search"
        self.__base_url_opensky = "https://opensky-network.org/api/states/all"
        self.__headers = {
            "User-Agent": "AirplaneTracker/1.0 (contact: user@example.com)"
        }

    def __connect(self, url: str, params: dict = None) -> requests.Response:
        """Private method to send requests and check status codes."""
        response = requests.get(url, params=params, headers=self.__headers)
        if response.status_code != 200:
            # In a real app we might raise an exception, here we return the response
            # to be checked by the caller or handle it.
            pass
        return response

    def connect(self) -> None:
        """Checks connection to APIs."""
        # Simple health check by calling base URLs or searching for a known entity
        res_nom = self.__connect(self.__base_url_nominatim, {"q": "Spain", "format": "json", "limit": 1})
        if res_nom.status_code != 200:
            print("Warning: nominatim.openstreetmap.org is unreachable.")
        
        # OpenSky doesn't have a simple health check without data, so we just check access
        # but avoid heavy requests.
        pass

    def get_coordinates(self, country_name: str) -> list:
        """Gets bounding box coordinates for a country."""
        params = {
            "q": country_name,
            "format": "json",
            "limit": 1
        }
        response = self.__connect(self.__base_url_nominatim, params)
        if response.status_code == 200:
            data = response.json()
            if data:
                # boundingbox: [south, north, west, east]
                return data[0].get("boundingbox")
        return None

    def get_aeroplanes(self, country_name: str) -> list:
        """Retrieves information about aeroplanes in the specified country."""
        bbox = self.get_coordinates(country_name)
        if not bbox:
            return []

        # bbox format: [lat_min, lat_max, lon_min, lon_max]
        # OpenSky params: lamin, lomin, lamax, lomax
        params = {
            "lamin": bbox[0],
            "lamax": bbox[1],
            "lomin": bbox[2],
            "lomax": bbox[3]
        }
        
        # Call connect before getting data as per requirement
        self.connect()
        
        response = self.__connect(self.__base_url_opensky, params)
        if response.status_code == 200:
            states = response.json().get("states", [])
            processed_data = []
            if states:
                for s in states:
                    processed_data.append({
                        "icao24": s[0],
                        "callsign": s[1].strip() if s[1] else "",
                        "origin_country": s[2],
                        "velocity": s[9] if s[9] is not None else 0.0,
                        "geo_altitude": s[13] if s[13] is not None else 0.0
                    })
            return processed_data
        return []

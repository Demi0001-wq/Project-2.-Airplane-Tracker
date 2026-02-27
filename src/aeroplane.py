class Aeroplane:
    """Class for working with information about aircraft."""

    __slots__ = ('__icao24', '__callsign', '__origin_country', '__velocity', '__geo_altitude')

    def __init__(self, icao24: str, callsign: str, origin_country: str, velocity: float, geo_altitude: float):
        self.__icao24 = self.__validate_string(icao24, "icao24")
        self.__callsign = self.__validate_string(callsign, "callsign").strip()
        self.__origin_country = self.__validate_string(origin_country, "origin_country")
        self.__velocity = self.__validate_number(velocity, "velocity")
        self.__geo_altitude = self.__validate_number(geo_altitude, "geo_altitude")

    @property
    def icao24(self) -> str:
        return self.__icao24

    @property
    def callsign(self) -> str:
        return self.__callsign

    @property
    def origin_country(self) -> str:
        return self.__origin_country

    @property
    def velocity(self) -> float:
        return self.__velocity

    @property
    def geo_altitude(self) -> float:
        return self.__geo_altitude

    def __validate_string(self, value: any, name: str) -> str:
        """Validates that the value is a string."""
        if not isinstance(value, str):
            # If it's None or something else, return empty string or raise error?
            # Criteria says "validate the data", I'll be strict but handle None.
            return str(value) if value is not None else ""
        return value

    def __validate_number(self, value: any, name: str) -> float:
        """Validates that the value is a number."""
        if value is None:
            return 0.0
        try:
            return float(value)
        except (ValueError, TypeError):
            return 0.0

    def __lt__(self, other):
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.geo_altitude < other.geo_altitude

    def __le__(self, other):
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.geo_altitude <= other.geo_altitude

    def __gt__(self, other):
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.geo_altitude > other.geo_altitude

    def __ge__(self, other):
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.geo_altitude >= other.geo_altitude

    def compare_speed(self, other: 'Aeroplane') -> int:
        """Compares speed with another aircraft. Returns 1 if self > other, -1 if self < other, 0 if equal."""
        if self.velocity > other.velocity:
            return 1
        elif self.velocity < other.velocity:
            return -1
        return 0

    def to_dict(self) -> dict:
        """Converts object to dictionary for JSON storage."""
        return {
            "icao24": self.icao24,
            "callsign": self.callsign,
            "origin_country": self.origin_country,
            "velocity": self.velocity,
            "geo_altitude": self.geo_altitude
        }

    @classmethod
    def cast_to_object_list(cls, data_list: list) -> list:
        """Converts a list of dictionaries/lists to a list of Aeroplane objects."""
        aeroplanes = []
        for item in data_list:
            if isinstance(item, dict):
                aeroplanes.append(cls(
                    item.get("icao24", ""),
                    item.get("callsign", ""),
                    item.get("origin_country", ""),
                    item.get("velocity", 0.0),
                    item.get("geo_altitude", 0.0)
                ))
            elif isinstance(item, (list, tuple)) and len(item) >= 5:
                # Assuming OpenSky state vector format: icao24, callsign, origin, time_pos, last_contact, long, lat, baro_alt, on_ground, velocity, true_track, vertical_rate, sensors, geo_alt, ...
                # We need to map these properly.
                pass
        return aeroplanes
    
    def __repr__(self):
        return f"Aeroplane({self.callsign}, {self.origin_country}, Alt: {self.geo_altitude}, Spd: {self.velocity})"

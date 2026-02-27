import json
import os
from src.file_saver_abc import FileSaverAbstract
from src.aeroplane import Aeroplane

class JSONSaver(FileSaverAbstract):
    """Class for saving aircraft information to a JSON file."""

    def __init__(self, filename: str = "aeroplanes.json"):
        self.__filename = filename
        # Ensure file exists
        if not os.path.exists(self.__filename):
            with open(self.__filename, 'w', encoding='utf-8') as f:
                json.dump([], f)

    @property
    def filename(self) -> str:
        return self.__filename

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Adds aeroplane information to the file without duplicates."""
        data = self.__read_file()
        
        # Avoid duplicates based on icao24
        if not any(item.get('icao24') == aeroplane.icao24 for item in data):
            data.append(aeroplane.to_dict())
            self.__write_file(data)

    def get_aeroplanes(self, criteria: dict) -> list:
        """Retrieves data based on criteria (e.g., {"origin_country": "Spain"})."""
        data = self.__read_file()
        if not criteria:
            return data
            
        filtered = []
        for item in data:
            match = True
            for key, value in criteria.items():
                if item.get(key) != value:
                    match = False
                    break
            if match:
                filtered.append(item)
        return filtered

    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Deletes aeroplane information from the file."""
        data = self.__read_file()
        # Filter out the one with matching icao24
        new_data = [item for item in data if item.get('icao24') != aeroplane.icao24]
        if len(new_data) < len(data):
            self.__write_file(new_data)

    def __read_file(self) -> list:
        """Private method to read data from JSON."""
        try:
            with open(self.__filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def __write_file(self, data: list) -> None:
        """Private method to write data to JSON."""
        with open(self.__filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

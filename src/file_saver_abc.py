from abc import ABC, abstractmethod

class FileSaverAbstract(ABC):
    """Abstract class for working with file storage."""

    @abstractmethod
    def add_aeroplane(self, aeroplane: object) -> None:
        """Adds aeroplane information to the file."""
        pass

    @abstractmethod
    def get_aeroplanes(self, criteria: dict) -> list:
        """Retrieves aeroplane data from the file based on criteria."""
        pass

    @abstractmethod
    def delete_aeroplane(self, aeroplane: object) -> None:
        """Deletes aeroplane information from the file."""
        pass

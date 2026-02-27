from abc import ABC, abstractmethod

class APIAbstract(ABC):
    """Abstract class for working with external APIs."""

    @abstractmethod
    def connect(self) -> None:
        """Establishes connection to the API service."""
        pass

    @abstractmethod
    def get_aeroplanes(self, country_name: str) -> list:
        """Retrieves information about aeroplanes in the specified country."""
        pass

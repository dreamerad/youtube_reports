from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseReport(ABC):

    @abstractmethod
    def filter_data(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def get_columns(self) -> List[str]:
        pass

    @abstractmethod
    def sort_data(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        pass

    def generate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        filtered = self.filter_data(data)
        sorted_data = self.sort_data(filtered)
        return sorted_data
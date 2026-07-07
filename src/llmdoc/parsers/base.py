"""Base parser interface."""

from abc import ABC, abstractmethod


class BaseParser(ABC):
    @abstractmethod
    def parse(self, source: str):
        raise NotImplementedError

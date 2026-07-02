import abc
from typing import List, Optional, Set

from model import Batch


class AbstractRepository(abc.ABC):
    """Domen ob'ektlarini saqlash uchun mavhum interfeys.

    Repository pattern domen modelini saqlash mexanizmidan (DB, ORM,
    xotira) ajratadi. Servis qatlami faqat shu interfeysga bog'lanadi.
    """

    @abc.abstractmethod
    def add(self, batch: Batch) -> None:
        raise NotImplementedError

    @abc.abstractmethod
    def get(self, reference: str) -> Batch:
        raise NotImplementedError

    @abc.abstractmethod
    def list(self) -> List[Batch]:
        raise NotImplementedError


class InMemoryRepository(AbstractRepository):
    """Xotira asosidagi repository — testlar va prototip uchun."""

    def __init__(self, batches: Optional[List[Batch]] = None) -> None:
        self._batches: Set[Batch] = set(batches or [])

    def add(self, batch: Batch) -> None:
        self._batches.add(batch)

    def get(self, reference: str) -> Batch:
        return next(b for b in self._batches if b.reference == reference)

    def list(self) -> List[Batch]:
        return list(self._batches)

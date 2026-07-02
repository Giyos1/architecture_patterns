import pytest

from model import Batch, Orderline
from repository import InMemoryRepository


def test_repository_can_add_and_get_a_batch():
    repo = InMemoryRepository()
    batch = Batch('batch-001', 'TABLE', 100, eta=None)
    repo.add(batch)

    assert repo.get('batch-001') == batch


def test_get_returns_batch_with_its_allocations():
    repo = InMemoryRepository()
    batch = Batch('batch-001', 'TABLE', 100, eta=None)
    line = Orderline('order-001', 'TABLE', 10)
    batch.allocate(line)
    repo.add(batch)

    retrieved = repo.get('batch-001')
    assert retrieved.available_quantity == 90


def test_list_returns_all_added_batches():
    repo = InMemoryRepository()
    batch1 = Batch('batch-001', 'TABLE', 100, eta=None)
    batch2 = Batch('batch-002', 'CHAIR', 50, eta=None)
    repo.add(batch1)
    repo.add(batch2)

    assert set(repo.list()) == {batch1, batch2}


def test_can_initialise_repository_with_batches():
    batch = Batch('batch-001', 'TABLE', 100, eta=None)
    repo = InMemoryRepository([batch])

    assert repo.get('batch-001') == batch


def test_get_raises_when_batch_not_found():
    repo = InMemoryRepository()

    with pytest.raises(StopIteration):
        repo.get('nonexistent')

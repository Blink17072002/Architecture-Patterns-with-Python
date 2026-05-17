from datetime import date
from model import Batch, OrderLine


def test_allocating_to_a_batch_reduces_available_quantity():
    batch = Batch(ref='Batch-001', sku='SMALL-TABLE', qty=20, eta=date.today())
    line = OrderLine(orderid='Order-ref', sku='SMALL-TABLE', qty=2)

    batch.allocate(line)
    assert batch.available_quantity == 18

def make_batch_and_line(sku, batch_qty, line_qty):
    return(
        Batch('batch-001', sku, batch_qty, eta=date.today()),
        OrderLine('order-ref', sku, line_qty)
    )

def test_can_allocate_if_available_greater_than_required():
    large_batch, small_line = make_batch_and_line('ELEGANT-LAMP', 20, 2)
    # large_batch.allocate(small_line)

    assert large_batch.can_allocate(small_line)

def test_cannot_allocate_if_available_smaller_than_required():
    small_batch, large_line = make_batch_and_line('ELEGANT-LAMP', 2, 20)
    assert small_batch.can_allocate(large_line) is False

def test_can_allocate_if_available_equal_to_required():
    batch, line = make_batch_and_line('SMALL-TORCH', 20, 20)
    assert batch.can_allocate(line)

def test_cannot_allocate_if_skus_do_not_match():
    batch = Batch('batch-001', 'Small-torch', 20, date.today())
    line = OrderLine('order-ref', 'Big-torch', 20)

    assert batch.can_allocate(line) is False

def can_only_deallocate_allocated_lines():
    batch = Batch('batch-002', 'Bathroom-Showers', 20, eta=None)
    unallocated_line = OrderLine('ref-002', 'Bathroom-Showers', 2)
    batch.deallocate(unallocated_line)

    assert batch.available_quantity == 20

def test_allocation_is_idempotent():
    batch, line = make_batch_and_line('WOODEN-CHAIR', 20, 2)
    batch.allocate(line)
    batch.allocate(line)
    assert batch.available_quantity == 18
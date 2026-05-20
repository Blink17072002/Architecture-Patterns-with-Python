from dataclasses import dataclass
from typing import Optional, List
from datetime import date



class OutOfStock(Exception):
    pass


def allocate(line: OrderLine, batches: List[Batch]) -> str: # a standalone function for domain service
    batch = next(b for b in sorted(batches) if b.can_allocate(line)) # this is a generator, not a list comp
    batch.allocate(line)
    return batch.reference

@dataclass(frozen=True)
class OrderLine:
    orderid: str
    sku: str
    qty: int


class Batch:
    def __init__(self, ref: str, sku: str, qty: int, eta: Optional[date]):
        self.reference = ref
        self.sku = sku
        self.eta = eta  # ETA - Estimated Time of Arrival
        self._purchased_quantity = qty
        self._allocations = set() # type - OrderLine

    def __eq__(self, other): # determines the behavior of the objects when the == operator is used
        if not isinstance(other, Batch):
            return False
        return other.reference == self.reference

    def __gt__(self, other):
        if self.eta is None:
            return False
        if other.eta is None:
            return True
        return self.eta > other.eta
    
    # the magic method used to control the behavior of obects when you add them to sets or use them as dict keys;
    def __hash__(self):
        return hash(self.reference)

    def allocate(self, line: OrderLine):
        if self.can_allocate(line):
            self._allocations.add(line)
        # self.available_qty -= line.qty

    def deallocate(self, line: OrderLine):
        if line in self._allocations:
            self._allocations.remove(line)

    @property
    def allocated_quantity(self):
        return sum(line.qty for line in self._allocations) # also a generator

    @property
    def available_quantity(self):
        return self._purchased_quantity - self.allocated_quantity

    def can_allocate(self, line: OrderLine):
        return self.sku == line.sku and self.available_quantity >= line.qty

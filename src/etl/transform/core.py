from typing import Iterable, Iterator
from etl.models import Customer

def normalize_customer(rows:Iterable[dict]) -> Iterator[Customer]:
    for r in rows:
        yield Customer(**r)
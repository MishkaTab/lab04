import random
from typing import Generator

def random_array(size: int, seed: int | None = None) -> Generator:
    randomgen = random.Random(seed)

    for _ in range(size):
        yield randomgen.randint(-size, size)


def sorted_array(size: int, seed: int | None = None) -> Generator:
    yield from sorted(random_array(size, seed))


def reverse_array(size: int, seed: int | None = None) -> Generator:
    yield from sorted(random_array(size, seed), reverse=True)


def almost_sorted_array(size: int, seed: int | None = None) -> Generator:
    array = list(sorted_array(size, seed))

    if size >= 2:
        randomgen = random.Random(seed)
        randid = randomgen.randint(0, size - 2)
        array[randid], array[randid + 1] = array[randid + 1], array[randid]

    yield from array


def duplicates_array(size: int, seed: int | None = None) -> Generator:
    randomgen = random.Random(seed)

    for _ in range(size):
        yield randomgen.randint(0, 4)

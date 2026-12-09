from time import perf_counter

if __package__:
    from .generators import random_array, sorted_array, reverse_array, almost_sorted_array, duplicates_array
    from .sorts import selection_sort, merge_sort
    from .constants import SIZE_OF_BENCHMARK_TESTS
else:
    from generators import random_array, sorted_array, reverse_array, almost_sorted_array, duplicates_array
    from sorts import selection_sort, merge_sort
    from constants import SIZE_OF_BENCHMARK_TESTS

def benchmark_of_sorts(func, array: list[int]) -> float:

    total_time = 0.0

    for _ in range(5):

        copy_array = array.copy()

        start_time = perf_counter()
        func(copy_array)
        end_time = perf_counter()

        total_time += end_time - start_time

    return total_time/5


def run_benchmark() -> None:
    generators = [
        ("Случайный", random_array),
        ("Отсортированный (возр.)", sorted_array),
        ("Отсортированный (убыв.)", reverse_array),
        ("Почти отсортированный", almost_sorted_array),
        ("Случайный (дубликаты)", duplicates_array),
    ]

    print("| Набор | Размер | Выбор, с | Слияние, с |")
    print("|---|---:|---:|---:|")

    for size in SIZE_OF_BENCHMARK_TESTS:

        for name, generate in generators:
            
            array = list(generate(size, seed=42))

            selection_time = benchmark_of_sorts(selection_sort, array)
            merge_time = benchmark_of_sorts(merge_sort, array)

            print(f"| {name} | {size} | {selection_time:.6f} | {merge_time:.6f} |")



if __name__ == "__main__":
    run_benchmark()

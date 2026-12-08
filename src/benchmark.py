import time

from src.generator import randgen, sortedgen, reversegen, quitesortgen, lotofdpcgen
from src.sort import bubble_sort, quick_sort


def run_benchmark():
    sizes = [100, 1000, 10000]
    repeats = 5
    
    generators = {
        "random": randgen,
        "sorted": sortedgen,
        "reversed": reversegen,
        "almost_sorted": lambda size,seed: quitesortgen(size,left=20,seed=seed),
        "many_duplicates": lambda size,seed:lotofdpcgen(size,unique=10,seed=seed)
    }

    results = [] 
    results.append("| Алгоритм | Тип данных | Размер | Время (сек) |")
    results.append("|---|---|---|---|")

    sorts = {
        "bubble_sort": bubble_sort,
        "quick_sort": quick_sort
    }

    for sort_name, sort_func in sorts.items():
        for gen_name, gen_func in generators.items():
            for size in sizes:
                if sort_name == "bubble_sort" and size == 10000:
                    print(f"| {sort_name} | {gen_name} | {size} | SKIP (слишком долго) |")
                    results.append(f"| {sort_name} | {gen_name} | {size} | SKIP (слишком долго) |")
                    continue
                base_data = gen_func(size, seed=42)
                times = []
                for _ in range(repeats):
                    data_copy = base_data.copy()
                    start_time = time.perf_counter()
                    sort_func(data_copy)
                    end_time = time.perf_counter()
                    
                    times.append(end_time - start_time)
                avg_time = sum(times) / repeats
                row=f"| {sort_name} | {gen_name} | {size} | {avg_time:.6f} |"
                results.append(row)
                print(row)
                print(f"Done: {sort_name} | {gen_name} | {size}")

    with open("benchmark_results.md", "w", encoding="utf-8") as f:
        f.write("\n".join(results))
    print("Результаты сохранены в benchmark_results.md")

if __name__ == "__main__":
    run_benchmark()

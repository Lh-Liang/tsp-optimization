import time
import sys
sys.path.insert(0, '.')

from tsp import generate_cities, solve_tsp_brute_force, calculate_total_distance

# Benchmark: solve TSP for 20 cities and measure time
cities = generate_cities(20, 42)

start = time.perf_counter()
route = solve_tsp_brute_force(cities)
distance = calculate_total_distance(route, cities)
elapsed = (time.perf_counter() - start) * 1000  # ms

# Output: lower is better (minimize time)
print(f"{elapsed:.2f}")

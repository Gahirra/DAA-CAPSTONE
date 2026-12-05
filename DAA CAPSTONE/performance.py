
# Mini Courier Planner
# Performance Testing of All Four Algorithms

import time
import random
import matplotlib.pyplot as plt

from parcel import merge_sort
from knapsack import knapsack
from graph import dijkstra
from tsp import nearest_neighbor_tsp


# Generate sample parcels
def generate_parcels(n):

    data = []

    priorities = ["High", "Medium", "Low"]

    for i in range(n):

        data.append({
            "id": f"P{i+1}",
            "weight": random.randint(1, 10),
            "priority": random.choice(priorities),
            "value": random.randint(20, 100)
        })

    return data


# Generate connected delivery graph
def generate_graph(n):

    graph = {str(i): [] for i in range(n)}

    # Connect every location in a ring
    for i in range(n):

        next_node = (i + 1) % n

        weight = random.randint(1, 20)

        graph[str(i)].append((str(next_node), weight))
        graph[str(next_node)].append((str(i), weight))

    # Add additional roads
    for _ in range(n):

        u, v = random.sample(range(n), 2)

        weight = random.randint(1, 20)

        graph[str(u)].append((str(v), weight))
        graph[str(v)].append((str(u), weight))

    return graph


# Measure average execution time
def measure_time(function, repetitions=3):

    times = []

    for _ in range(repetitions):

        start = time.perf_counter()

        function()

        end = time.perf_counter()

        times.append(end - start)

    return sum(times) / repetitions


# Dataset sizes
sizes = [10, 20, 30, 40, 50]

# Store execution times
sorting_times = []
knapsack_times = []
dijkstra_times = []
tsp_times = []


def run_performance_testing():

    random.seed(42)

    for n in sizes:

        print("\nTesting input size:", n)

        parcels_data = generate_parcels(n)
        delivery_graph = generate_graph(n)

        capacity = n * 5

        # Merge Sort
        sorting_time = measure_time(
            lambda: merge_sort(parcels_data)
        )

        # Knapsack
        knapsack_time = measure_time(
            lambda: knapsack(parcels_data, capacity)
        )

        # Dijkstra
        dijkstra_time = measure_time(
            lambda: dijkstra(delivery_graph, "0")
        )

        # Nearest Neighbor TSP
        tsp_time = measure_time(
            lambda: nearest_neighbor_tsp(delivery_graph, "0")
        )

        sorting_times.append(sorting_time)
        knapsack_times.append(knapsack_time)
        dijkstra_times.append(dijkstra_time)
        tsp_times.append(tsp_time)

        print("Merge Sort:", sorting_time)
        print("Knapsack:", knapsack_time)
        print("Dijkstra:", dijkstra_time)
        print("TSP:", tsp_time)


# Display performance results
def display_results():

    print("\n========== PERFORMANCE REPORT ==========")

    print("Input | Sorting | Knapsack | Dijkstra | TSP")

    for i in range(len(sizes)):

        print(
            sizes[i],
            "|", sorting_times[i],
            "|", knapsack_times[i],
            "|", dijkstra_times[i],
            "|", tsp_times[i]
        )


# Generate runtime charts
def generate_charts():

    plt.figure(figsize=(12, 8))

    algorithms = [
        ("Merge Sort", sorting_times),
        ("0/1 Knapsack", knapsack_times),
        ("Dijkstra", dijkstra_times),
        ("Nearest Neighbor TSP", tsp_times)
    ]

    for i, (name, times) in enumerate(algorithms):

        plt.subplot(2, 2, i + 1)

        plt.plot(sizes, times, marker="o")

        plt.title(name)
        plt.xlabel("Input Size")
        plt.ylabel("Execution Time (seconds)")
        plt.grid(True)

    plt.tight_layout()

    plt.savefig("runtime_comparison.png")

    plt.show()


if __name__ == "__main__":

    run_performance_testing()

    display_results()

    generate_charts()

    print("\nRuntime chart saved as runtime_comparison.png")

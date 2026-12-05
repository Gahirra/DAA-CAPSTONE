
# MINI COURIER PLANNER
# Complete Integrated Application

from parcel import parcels, merge_sort
from knapsack import knapsack
from graph import graph, dijkstra, get_path
from tsp import nearest_neighbor_tsp


def main():

    print("\n===================================")
    print("       MINI COURIER PLANNER")
    print("===================================")

    # STEP 1: SORT PARCELS
    print("\n1. PARCEL PRIORITIZATION")

    sorted_parcels = merge_sort(parcels)

    for p in sorted_parcels:
        print(
            p["id"],
            "| Priority:", p["priority"],
            "| Weight:", p["weight"], "kg",
            "| Destination:", p["destination"]
        )

    # STEP 2: KNAPSACK
    print("\n2. OPTIMAL PACKAGE SELECTION")

    capacity = 10

    selected, max_value, dp = knapsack(
        sorted_parcels, capacity
    )

    for p in selected:
        print(
            p["id"],
            "| Weight:", p["weight"], "kg",
            "| Value:", p["value"]
        )

    total_weight = sum(p["weight"] for p in selected)

    print("Vehicle Capacity:", capacity, "kg")
    print("Total Weight:", total_weight, "kg")
    print("Maximum Value:", max_value)

    # STEP 3: DIJKSTRA
    print("\n3. SHORTEST DELIVERY PATHS")

    distances, previous = dijkstra(graph, "W")

    for location in graph:

        print(
            "W to", location,
            "=", distances[location], "km"
        )

    # STEP 4: TSP ROUTE
    print("\n4. FINAL DELIVERY ROUTE")

    destinations = list(
        dict.fromkeys(
            p["destination"] for p in selected
        )
    )

    route, total_distance, all_distances, all_previous = (
        nearest_neighbor_tsp(
            graph, "W", destinations
        )
    )

    print("Selected Destinations:", destinations)
    print("Delivery Route:", " -> ".join(route))

    for i in range(len(route) - 1):

        source = route[i]
        destination = route[i + 1]

        path = get_path(
            all_previous[source],
            destination
        )

        print(
            source, "to", destination,
            ":", " -> ".join(path),
            "|", all_distances[source][destination], "km"
        )

    print("Total Delivery Distance:", total_distance, "km")

    print("\n===================================")
    print("       DELIVERY PLAN COMPLETED")
    print("===================================")


if __name__ == "__main__":
    main()

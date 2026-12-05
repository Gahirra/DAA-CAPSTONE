
from graph import graph, dijkstra, get_path


def nearest_neighbor_tsp(graph, start, destinations=None):

    # Calculate shortest distances from every location
    all_distances = {}
    all_previous = {}

    for node in graph:
        distances, previous = dijkstra(graph, node)

        all_distances[node] = distances
        all_previous[node] = previous

    # If no destinations are provided, visit every location
    if destinations is None:
        destinations = list(graph.keys())

    # Remove the starting warehouse from delivery destinations
    unvisited = set(destinations)
    unvisited.discard(start)

    current = start
    route = [start]
    total_distance = 0

    # Visit the nearest unvisited destination
    while unvisited:

        next_node = min(
            unvisited,
            key=lambda node: all_distances[current][node]
        )

        total_distance += all_distances[current][next_node]

        route.append(next_node)
        unvisited.remove(next_node)

        current = next_node

    # Return to the warehouse
    total_distance += all_distances[current][start]
    route.append(start)

    return route, total_distance, all_distances, all_previous


def display_route(route, total_distance, all_distances, all_previous):

    print("\n========== DELIVERY ROUTE ==========")

    print("Final Route:", " -> ".join(route))

    print("\nRoute Details:")

    for i in range(len(route) - 1):

        source = route[i]
        destination = route[i + 1]

        path = get_path(
            all_previous[source],
            destination
        )

        distance = all_distances[source][destination]

        print(
            source, "to", destination,
            ":", " -> ".join(path),
            "| Distance:", distance, "km"
        )

    print("\nTotal Delivery Distance:", total_distance, "km")

    print("====================================")


if __name__ == "__main__":

    starting_location = "W"

    route, total_distance, all_distances, all_previous = (
        nearest_neighbor_tsp(graph, starting_location)
    )

    display_route(
        route,
        total_distance,
        all_distances,
        all_previous
    )

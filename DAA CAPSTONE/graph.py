
# Mini Courier Planner
# Dijkstra's Shortest Path Algorithm

import heapq

# Graph representation using Adjacency List

graph = {
    "W": [("A", 4), ("B", 2)],
    "A": [("W", 4), ("B", 1), ("C", 5)],
    "B": [("W", 2), ("A", 1), ("C", 8), ("D", 10)],
    "C": [("A", 5), ("B", 8), ("D", 2)],
    "D": [("B", 10), ("C", 2)]
}


def dijkstra(graph, start):

    # Initially all distances are infinity
    distances = {node: float('inf') for node in graph}

    # Store previous node for path reconstruction
    previous = {node: None for node in graph}

    distances[start] = 0

    # Priority queue
    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        # Ignore outdated entries
        if current_distance > distances[current_node]:
            continue

        # Visit neighboring nodes
        for neighbor, weight in graph[current_node].items() if isinstance(graph[current_node], dict) else graph[current_node]:

            distance = current_distance + weight

            # Update if shorter path is found
            if distance < distances[neighbor]:

                distances[neighbor] = distance
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (distance, neighbor)
                )

    return distances, previous


def get_path(previous, destination):

    path = []

    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    return path


def display_routes(distances, previous, start):

    print("\n========== DIJKSTRA SHORTEST PATH ==========")

    for destination in distances:

        path = get_path(previous, destination)

        print(
            start, "to", destination,
            "| Distance:", distances[destination], "km",
            "| Path:", " -> ".join(path)
        )


if __name__ == "__main__":

    source = "W"

    distances, previous = dijkstra(graph, source)

    display_routes(distances, previous, source)

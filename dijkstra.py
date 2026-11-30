# Dijkstra's Shortest Path Algorithm
# Uses Priority Queue (Min Heap)

import heapq


def dijkstra(graph, start, destination):

    # Step 1: Initialize distances
    distances = {}

    for location in graph:
        distances[location] = float('inf')

    distances[start] = 0

    # Step 2: Store previous locations
    parent = {}

    for location in graph:
        parent[location] = None

    # Step 3: Create priority queue
    priority_queue = [(0, start)]

    # Step 4: Process locations
    while priority_queue:

        current_distance, current_location = heapq.heappop(priority_queue)

        # Skip outdated entries
        if current_distance > distances[current_location]:
            continue

        # Stop when destination is reached optimally
        if current_location == destination:
            break

        # Step 5: Check neighboring locations
        for neighbor, weight in graph[current_location]:

            new_distance = current_distance + weight

            # Step 6: Update shorter distance
            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance

                parent[neighbor] = current_location

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    # Step 7: Check whether destination is reachable
    if distances[destination] == float('inf'):
        return None, float('inf')

    # Step 8: Reconstruct shortest path
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    return path, distances[destination]
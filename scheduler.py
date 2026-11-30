from dijkstra import dijkstra

def greedy_delivery_schedule(graph, start, deliveries):
    current = start
    pending = list(deliveries)

    if start in pending:
        pending.remove(start)

    route = [start]
    total_distance = 0

    while pending:
        nearest_location = None
        shortest_distance = float("inf")

        for location in pending:
            path, distance = dijkstra(graph, current, location)

            if path is not None and distance < shortest_distance:
                shortest_distance = distance
                nearest_location = location

        if nearest_location is None:
            print("Some delivery locations are unreachable!")
            return route, total_distance, pending

        path, distance = dijkstra(graph, current, nearest_location)

        route.extend(path[1:])
        total_distance += distance

        current = nearest_location
        pending.remove(nearest_location)

    return route, total_distance, pending
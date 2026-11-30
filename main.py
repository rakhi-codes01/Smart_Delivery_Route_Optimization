from visualization import draw_graph
from graph import DeliveryGraph
from dijkstra import dijkstra
from scheduler import greedy_delivery_schedule



# Create delivery graph
delivery = DeliveryGraph()

# Add locations
for location in ["A", "B", "C", "D", "E"]:
    delivery.add_location(location)

# Add roads
delivery.add_road("A", "B", 4)
delivery.add_road("A", "C", 8)
delivery.add_road("B", "C", 2)
delivery.add_road("B", "D", 5)
delivery.add_road("C", "D", 3)
delivery.add_road("C", "E", 6)
delivery.add_road("D", "E", 2)


# Display graph
delivery.display_graph()

# Find shortest route
print("\n===== SHORTEST ROUTE FINDER =====")

start = input("Enter starting location: ").upper()
destination = input("Enter destination: ").upper()

if start not in delivery.graph or destination not in delivery.graph:
    print("Invalid location!")

else:
    path, distance = dijkstra(
        delivery.graph,
        start,
        destination
    )

    if path is None:
        print("No route available!")

    else:
        print("Shortest Route:", " -> ".join(path))
        print("Total Distance:", distance, "km")
        draw_graph(delivery.graph, path)
# Greedy Delivery Scheduling
print("\n===== GREEDY DELIVERY SCHEDULING =====")

delivery_input = input(
    "Enter delivery locations separated by commas (e.g. B,C,D,E): "
).upper()

deliveries = [x.strip() for x in delivery_input.split(",")]

if any(x not in delivery.graph for x in deliveries):
    print("Invalid delivery location!")
else:
    schedule, total_distance, _ = greedy_delivery_schedule(
        delivery.graph, start, deliveries
    )

    print("Optimized Delivery Schedule:", " -> ".join(schedule))
    print("Total Delivery Distance:", total_distance, "km")

    draw_graph(delivery.graph, schedule)
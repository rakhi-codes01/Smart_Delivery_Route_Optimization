# Smart Delivery Route Optimization
# Graph Representation using Adjacency List

class DeliveryGraph:

    def __init__(self):
        self.graph = {}

    # Add a delivery location
    def add_location(self, location):
        if location not in self.graph:
            self.graph[location] = []
            print(location, "added successfully!")
        else:
            print("Location already exists!")

    # Add a road between two locations
    def add_road(self, source, destination, distance):

        if source not in self.graph or destination not in self.graph:
            print("Error: Location does not exist!")
            return

        if distance <= 0:
            print("Error: Distance must be positive!")
            return

        self.graph[source].append((destination, distance))
        self.graph[destination].append((source, distance))

        print("Road added successfully!")

    # Display all locations and roads
    def display_graph(self):

        print("\n===== DELIVERY LOCATION GRAPH =====")

        for location in self.graph:
            print(location, "->", self.graph[location])


# Create graph object
delivery = DeliveryGraph()

# Add locations
for location in ["A", "B", "C", "D", "E"]:
    delivery.add_location(location)

# Add roads with distances
delivery.add_road("A", "B", 4)
delivery.add_road("A", "C", 8)
delivery.add_road("B", "C", 2)
delivery.add_road("B", "D", 5)
delivery.add_road("C", "D", 3)
delivery.add_road("C", "E", 6)
delivery.add_road("D", "E", 2)

# Display graph
delivery.display_graph()
import unittest

from graph import DeliveryGraph
from dijkstra import dijkstra


class TestDeliverySystem(unittest.TestCase):

    def setUp(self):
        self.delivery = DeliveryGraph()

        for location in ["A", "B", "C", "D"]:
            self.delivery.add_location(location)

        self.delivery.add_road("A", "B", 4)
        self.delivery.add_road("B", "C", 2)
        self.delivery.add_road("C", "D", 3)

    # Test 1: Valid shortest route
    def test_valid_route(self):
        path, distance = dijkstra(
            self.delivery.graph, "A", "D"
        )
        self.assertEqual(path, ["A", "B", "C", "D"])
        self.assertEqual(distance, 9)

    # Test 2: Same starting and ending location
    def test_same_location(self):
        path, distance = dijkstra(
            self.delivery.graph, "A", "A"
        )
        self.assertEqual(path, ["A"])
        self.assertEqual(distance, 0)

    # Test 3: Disconnected locations
    def test_no_route(self):
        self.delivery.add_location("E")

        path, distance = dijkstra(
            self.delivery.graph, "A", "E"
        )
        self.assertIsNone(path)
        self.assertEqual(distance, float("inf"))

    # Test 4: Invalid road
    def test_invalid_road(self):
        self.delivery.add_road("A", "Z", 5)
        self.assertNotIn("Z", self.delivery.graph)

    # Test 5: Invalid distance
    def test_invalid_distance(self):
        self.delivery.add_road("A", "B", -5)

        path, distance = dijkstra(
            self.delivery.graph, "A", "B"
        )
        self.assertEqual(distance, 4)


if __name__ == "__main__":
    unittest.main()
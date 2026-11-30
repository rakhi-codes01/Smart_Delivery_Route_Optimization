Smart Delivery Route Optimization System

DSA Capstone Project

Student Details

- Name: Rakhi
- Roll Number: 2601940038
- Section: A
- Project Title: Smart Delivery Route Optimization System
- Subject: Data Structures and Algorithms (DSA)

1. Project Overview

The Smart Delivery Route Optimization System is a Python-based application designed to find the shortest delivery routes and optimize the order of multiple deliveries.

The project uses graph data structures, Dijkstra's shortest path algorithm, a greedy scheduling approach, and visualization techniques to make delivery planning more efficient.

2. Objectives

- Represent delivery locations using a graph.
- Find the shortest route between two locations.
- Optimize multiple delivery locations using a greedy algorithm.
- Display delivery routes graphically.
- Analyze algorithm performance for different graph sizes.
- Handle invalid locations and unavailable routes.

3. Technologies Used

- Python
- Visual Studio Code
- NetworkX
- Matplotlib
- Heap / Priority Queue
- Graph Data Structure

4. Data Structures and Algorithms

Graph

An adjacency-list graph represents delivery locations and roads. Each road stores the distance between two locations.

Priority Queue

Python's "heapq" module is used in Dijkstra's algorithm to efficiently select the next location with the smallest known distance.

Dijkstra's Algorithm

Used to calculate the shortest path between a starting location and a destination.

Greedy Algorithm

Used to select the nearest available delivery location at each step and create a delivery schedule.

5. Project Features

1. Add and display delivery locations.
2. Represent roads and distances between locations.
3. Find the shortest delivery route.
4. Generate a greedy delivery schedule.
5. Visualize the delivery graph and selected route.
6. Save route images as PNG files.
7. Measure execution time for different graph sizes.
8. Generate a performance comparison chart.

6. Project Files

File / Folder| Description
"main.py"| Main program
"graph.py"| Graph implementation
"dijkstra.py"| Shortest path algorithm
"scheduler.py"| Greedy delivery scheduling
"visualization.py"| Graph and route visualization
"performance.py"| Algorithm performance analysis
"output/"| Generated PNG images
"screenshots/"| Project screenshots

7. Installation

Install the required Python libraries using:

pip install matplotlib networkx pandas

8. How to Run the Project

Open the project folder in VS Code.

Open the terminal and execute:

python main.py

To run the performance analysis separately:

python performance.py

Follow the instructions displayed in the terminal.

9. Sample Output

For the sample graph, the shortest route from A to E is:

A → B → D → E

Total Distance: 11 km

The program also generates a graphical representation of the route and saves it in the output folder.

10. Performance Analysis

The performance module measures the execution time of Dijkstra's algorithm for different numbers of locations.

The results are plotted using Matplotlib and saved as a PNG chart.

The expected time complexity of Dijkstra's algorithm using an adjacency list and binary heap is:

O((V + E) log V)

where:

- V = Number of vertices (locations)
- E = Number of edges (roads)

11. Testing

The project can be tested with:

- Valid starting and destination locations.
- Invalid location names.
- Different delivery sequences.
- Disconnected locations.
- Different graph sizes.
- Positive road distances.

12. Applications

- Courier and parcel delivery services.
- E-commerce delivery planning.
- Logistics and transportation systems.
- Route planning for delivery vehicles.

13. Conclusion

The Smart Delivery Route Optimization System demonstrates how data structures and algorithms can solve practical route-planning problems. It combines graph representation, Dijkstra's shortest path algorithm, greedy scheduling, visualization, and performance analysis in one Python project.

The project helps understand the practical application of DSA concepts in delivery and logistics management.

14. Author

Developed by: Rakhi
Roll Number: 2601940038
Section: A
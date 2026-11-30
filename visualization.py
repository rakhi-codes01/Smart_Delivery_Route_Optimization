import networkx as nx
import matplotlib.pyplot as plt
import os


# Create output folder automatically
os.makedirs("output", exist_ok=True)


def draw_graph(graph, shortest_path=None):

    G = nx.Graph()

    # Add locations and roads
    for location in graph:
        for neighbor, distance in graph[location]:
            G.add_edge(
                location,
                neighbor,
                weight=distance
            )

    # Position of nodes
    pos = nx.spring_layout(G, seed=42)

    # Draw all locations
    nx.draw_networkx_nodes(
        G, pos,
        node_color="lightblue",
        node_size=1800
    )

    # Draw all roads
    nx.draw_networkx_edges(
        G, pos,
        edge_color="gray",
        width=2
    )

    # Draw location names
    nx.draw_networkx_labels(
        G, pos,
        font_size=12,
        font_weight="bold"
    )

    # Show road distances
    labels = nx.get_edge_attributes(G, "weight")

    nx.draw_networkx_edge_labels(
        G, pos,
        edge_labels=labels
    )

    # Highlight shortest route
    if shortest_path and len(shortest_path) > 1:

        path_edges = list(zip(
            shortest_path,
            shortest_path[1:]
        ))

        nx.draw_networkx_edges(
            G, pos,
            edgelist=path_edges,
            edge_color="red",
            width=4
        )

    plt.title("Smart Delivery Route Optimization")
    plt.axis("off")

    # Save PNG image
    if shortest_path:
        filename = "output/shortest_route.png"
    else:
        filename = "output/delivery_graph.png"

    plt.savefig(filename, dpi=300, bbox_inches="tight")

    print("Image saved successfully:", filename)

    plt.show()
    plt.close()
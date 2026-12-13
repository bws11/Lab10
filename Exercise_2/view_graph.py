import networkx as nx
import matplotlib.pyplot as plt

# Verticies: 8
# Edges: 10

# Direct neighbours of node A: B, C, D

graph = nx.Graph()
graph.add_edges_from([
    ("A", "B"),
    ("A", "C"),
    ("A", "D"),
    ("B", "E"),
    ("B", "F"),
    ("E", "F"),
    ("F", "H"),
    ("H", "C"),
    ("H", "G"),
    ("G", "D")
])

nx.draw(graph, with_labels=True)
plt.show()
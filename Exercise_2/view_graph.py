import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()
# add edges
G.add_edges_from([
    ("A", "B"),
    ("A", "C"),
    ("B", "D")
])

nx.draw(G, with_labels=True)
plt.show()
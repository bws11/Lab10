import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Graph:
    def __init__(self):
        self.graph = nx.Graph()
    
    def add_edge(self, node_1, node_2): 
        self.graph.add_edge(node_1, node_2)
    
    def display(self): 
        nx.draw(self.graph, with_labels=True)
        plt.show()
    
    
    def breadth_first_search(self, start: str) -> list[str]:
        visited = {start}
        traversal = []
        queue = deque([start])

        while queue:
            node = queue.popleft()
            traversal.append(node)
            for neighbor in self.graph.neighbors(node):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal


    def depth_first_search(self, start: str) -> list[str]:
        visited = set()
        traversal = []
        stack = [start]

        while stack:
            node = stack.pop()
            if node in visited:
                continue

            visited.add(node)
            traversal.append(node)
            stack.extend(reversed(list(self.graph.neighbors(node))))

        return traversal
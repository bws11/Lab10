from collections import deque
import networkx as nx


def create_graph_from_dict(data: dict[str, list[str]]) -> nx.Graph:
    graph = nx.Graph()
    graph.add_edges_from(
        (node, neighbor)
        for node, neighbors in data.items()
        for neighbor in neighbors
    )
    return graph


def breadth_first_search(graph: nx.Graph, start: str) -> list[str]:
    visited = {start}
    traversal = []
    queue = deque([start])

    while queue:
        node = queue.popleft()
        traversal.append(node)
        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal


def depth_first_search(graph: nx.Graph, start: str) -> list[str]:
    visited = set()
    traversal = []
    stack = [start]

    while stack:
        node = stack.pop()
        if node in visited:
            continue

        visited.add(node)
        traversal.append(node)
        stack.extend(reversed(list(graph.neighbors(node))))

    return traversal
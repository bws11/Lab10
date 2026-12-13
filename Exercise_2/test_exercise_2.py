from Exercise_2.implementation_wth_classes import Graph
from Exercise_2.searching import *


def test_create_graph_from_dict():
    graph = create_graph_from_dict({"A": ["B", "C"], "B": ["D"]})

    assert set(graph.nodes) == {"A", "B", "C", "D"}
    assert graph.has_edge("A", "B")
    assert graph.has_edge("A", "C")
    assert graph.has_edge("B", "D")


def test_breadth_first_search_visits_nodes_by_level():
    graph = create_graph_from_dict({
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["D"],
        "X": ["Y"],
    })

    assert breadth_first_search(graph, "A") == ["A", "B", "C", "D"]


def test_depth_first_search_follows_each_branch_before_backtracking():
    graph = create_graph_from_dict({
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["D"],
        "X": ["Y"],
    })

    assert depth_first_search(graph, "A") == ["A", "B", "D", "C"]


def create_class_graph():
    graph = Graph()
    for node_1, node_2 in [
        ("A", "B"),
        ("A", "C"),
        ("B", "D"),
        ("C", "D"),
        ("X", "Y"),
    ]:
        graph.add_edge(node_1, node_2)
    return graph


def test_class_graph_breadth_first_search():
    graph = create_class_graph()

    assert graph.breadth_first_search("A") == ["A", "B", "C", "D"]


def test_class_graph_depth_first_search():
    graph = create_class_graph()

    assert graph.depth_first_search("A") == ["A", "B", "D", "C"]
    

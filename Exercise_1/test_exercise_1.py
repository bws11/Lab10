from tree import Tree, Node
import pytest

def test_insert_builds_binary_search_tree():
    my_tree = Tree(Node(15))
    root = my_tree.root
    my_tree.insert(12, root)
    my_tree.insert(18, root)
    my_tree.insert(14, root)
    my_tree.insert(20, root)

    assert root.left.data == 12
    assert root.left.right.data == 14
    assert root.right.data == 18
    assert root.right.right.data == 20


def test_plot_returns_edges():
    root = Node(10)
    root.left = Node(5)
    root.right = Node(15)
    root.left.left = Node(3)

    assert Tree(root).plot() == [[10, 5], [10, 15], [5, 3]]

pytest.main()
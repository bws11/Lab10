from tree import Tree, Node

values_to_add =  [27, 16, 88, 34, 65, 52, 77, 93, 4, 12, 29, 44, 92]

my_tree = Tree(Node(50))
root = my_tree.root
for value in values_to_add:
    my_tree.insert(value, root)

print(my_tree.plot())
print(my_tree.pre_order_traversal(root))
print(my_tree.post_order_traversal(root))
print(my_tree.search(27).data)

def count_leaf_nodes(tree: Tree) -> int:
    tree_data = tree.plot()
    leaf_nodes = set()
    
    for edge in tree_data:
        leaf_nodes.add(edge[0])
    return len(leaf_nodes)

print(count_leaf_nodes(my_tree))

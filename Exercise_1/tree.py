from Exercise_1.node import Node

class Tree:
    def __init__(self, root: Node):
        self.root = root


    def insert(self, key: int, node: Node | None) -> Node:
        """Insert a value within the binary tree"""
        if node is None:
            return Node(key)

        if key < node.data:
            node.left = self.insert(key, node.left)
        else:
            node.right = self.insert(key, node.right)

        return node


    def search(self, key: int) -> Node:
        """Searches for a key which will be
        associated to a node and return that"""
        node = self.root

        while node:
            if node is None:
                return node
            elif key < node:
                node = node.left
            elif key > node:
                node = node.right
            elif key == node.data:
                return node


    def height(self, root: Node) -> int:
        """Returns the length of the biggest 
        chain of nodes as an integer"""
        if root is None:
            return 0
        return 1 + max(self.height(root.left), self.height(root.right))


    def in_order_traversal(self, node: Node) -> list[Node]:
        # left -> root -> right
        result: list[Node] = []

        if node:
            result = self.in_order_traversal(node.left)
            result.append(node.data)
            result = result + self.in_order_traversal(node.right)
        return result


    def pre_order_traversal(self, node: Node) -> list[Node]:
        # root -> left -> right
        result: list[Node] = []

        if node:
            result.append(node.data)
            result = result + self.in_order_traversal(node.left) + self.in_order_traversal(node.right)
        return result


    def post_order_traversal(self, node: Node) -> list[Node]:
        # left -> right -> root
        result: list[Node] = []
        
        if node:
            result.append(node.data)
            result = self.in_order_traversal(node.left) + self.in_order_traversal(node.right) + result
        return result


    def minimum(self) -> int:
        """Gets the smallest value in the tree"""
        root = self.root

        while root:
            if root.left is  None:
                return root.data 
            else:
                root = root.left


    def maximum(self) -> int:
        """Gets the largest value in the tree"""
        root = self.root

        while root:
            if root.right is  None:
                return root.data 
            else:
                root = root.right


    def plot(self) -> list[list[int]]:
        """Plotted with edge lists"""
        plot_list: list[list[int]] = []
        pending = [self.root]
        index = 0

        while index < len(pending):
            node = pending[index]
            index += 1

            for child in (node.left, node.right):
                if child is not None:
                    plot_list.append([node.data, child.data])
                    pending.append(child)

        return plot_list
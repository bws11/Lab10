from implementation_wth_classes import Graph


g = Graph()
g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("A", "D")
g.add_edge("B", "E")
g.add_edge("B", "F")
g.add_edge("C", "H")
g.add_edge("D", "G")
g.add_edge("F", "H")
g.add_edge("G", "H")
g.add_edge("E", "F")
print(g.breadth_first_search("A"))
print(g.depth_first_search("A"))


# Depth first works by going as far down each branch as possible before going back on itself
# Breadth first works by exploring all nodes at the current depth before moving down further

# They are complete opposites


# dfs represents the biggest friend group possible
# bfs represents the biggest connection of friends to one common friend
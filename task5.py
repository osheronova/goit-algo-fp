from tree_viz import heap_to_tree, animate_traversal, dfs_nodes, bfs_nodes

if __name__ == "__main__":
    heap = [1, 3, 6, 5, 9, 8]
    root = heap_to_tree(heap)
    if root:
        animate_traversal(root, dfs_nodes, title="DFS traversal")
        animate_traversal(root, bfs_nodes, title="BFS traversal")

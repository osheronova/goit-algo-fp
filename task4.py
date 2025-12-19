from tree_viz import heap_to_tree, draw_tree

if __name__ == "__main__":
    heap = [1, 3, 6, 5, 9, 8]  # приклад масиву купи
    root = heap_to_tree(heap)
    if root:
        draw_tree(root, title="Heap as a Binary Tree")

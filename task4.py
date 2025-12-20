from tree_viz import heap_to_tree, draw_tree

if __name__ == "__main__":
    heap = [7, 1, 5, 3, 9, 11, 13]  # test example heap
    root = heap_to_tree(heap)
    if root:
        draw_tree(root, title="Heap as a Binary Tree")

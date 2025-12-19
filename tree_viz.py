import uuid
from collections import deque
from dataclasses import dataclass
from typing import Optional, Callable, List

import networkx as nx
import matplotlib.pyplot as plt


@dataclass
class Node:
    val: int
    color: str = "skyblue"
    left: Optional["Node"] = None
    right: Optional["Node"] = None
    id: str = ""

    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())


def add_edges(graph: nx.DiGraph, node: Optional[Node], pos: dict, x=0.0, y=0.0, layer=1):
    if node is None:
        return graph

    graph.add_node(node.id, color=node.color, label=node.val)

    if node.left:
        graph.add_edge(node.id, node.left.id)
        lx = x - 1 / 2 ** layer
        pos[node.left.id] = (lx, y - 1)
        add_edges(graph, node.left, pos, x=lx, y=y - 1, layer=layer + 1)

    if node.right:
        graph.add_edge(node.id, node.right.id)
        rx = x + 1 / 2 ** layer
        pos[node.right.id] = (rx, y - 1)
        add_edges(graph, node.right, pos, x=rx, y=y - 1, layer=layer + 1)

    return graph


def draw_tree(root: Node, title: str = "", pause: float | None = None):
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)

    colors = [n[1]["color"] for n in tree.nodes(data=True)]
    labels = {n[0]: n[1]["label"] for n in tree.nodes(data=True)}

    plt.clf()
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.axis("off")

    if pause is None:
        plt.show()
    else:
        plt.pause(pause)


def heap_to_tree(heap: List[int]) -> Optional[Node]:
    if not heap:
        return None
    nodes = [Node(v) for v in heap]
    for i in range(len(nodes)):
        li, ri = 2 * i + 1, 2 * i + 2
        if li < len(nodes):
            nodes[i].left = nodes[li]
        if ri < len(nodes):
            nodes[i].right = nodes[ri]
    return nodes[0]


def _lerp(a: int, b: int, t: float) -> int:
    return int(a + (b - a) * t)


def hex_gradient(n: int, dark=(18, 30, 60), light=(180, 220, 255)) -> List[str]:
    if n <= 1:
        r, g, b = light
        return [f"#{r:02X}{g:02X}{b:02X}"]
    out = []
    for i in range(n):
        t = i / (n - 1)
        r = _lerp(dark[0], light[0], t)
        g = _lerp(dark[1], light[1], t)
        b = _lerp(dark[2], light[2], t)
        out.append(f"#{r:02X}{g:02X}{b:02X}")
    return out


def dfs_nodes(root: Node) -> List[Node]:
    stack, out = [root], []
    while stack:
        node = stack.pop()
        out.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def bfs_nodes(root: Node) -> List[Node]:
    q, out = deque([root]), []
    while q:
        node = q.popleft()
        out.append(node)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return out


def animate_traversal(
    root: Node,
    order_fn: Callable[[Node], List[Node]],
    title: str,
    step_pause: float = 0.6,
):
    nodes = order_fn(root)
    palette = hex_gradient(len(nodes))

    # reset colors
    for n in nodes:
        n.color = "skyblue"

    plt.figure(figsize=(9, 6))
    for i, n in enumerate(nodes):
        n.color = palette[i]
        draw_tree(root, title=f"{title} — step {i+1}/{len(nodes)}", pause=step_pause)
    plt.show()

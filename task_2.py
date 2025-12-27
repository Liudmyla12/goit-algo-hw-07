from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    key: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


def insert(root: Optional[Node], key: int) -> Node:
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


def find_min(root: Optional[Node]) -> int:
    """
    Returns the minimum value in a BST/AVL tree.
    For BST/AVL: min is the leftmost node.
    """
    if root is None:
        raise ValueError("Tree is empty")

    current = root
    while current.left is not None:
        current = current.left
    return current.key


def build_demo_tree() -> Node:
    values = [10, 5, 3, 7, 20, 15, 30]
    root: Optional[Node] = None
    for v in values:
        root = insert(root, v)
    return root  # type: ignore


if __name__ == "__main__":
    root = build_demo_tree()
    print("Min value:", find_min(root))

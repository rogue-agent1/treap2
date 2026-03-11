#!/usr/bin/env python3
"""treap2 — Randomized BST (tree + heap) with split/merge. Zero deps."""
import random

class Node:
    __slots__ = ('key','priority','left','right','size')
    def __init__(self, key):
        self.key = key
        self.priority = random.random()
        self.left = self.right = None
        self.size = 1

def _size(n): return n.size if n else 0
def _update(n):
    if n: n.size = 1 + _size(n.left) + _size(n.right)

def split(node, key):
    if not node: return None, None
    if node.key <= key:
        node.right, right = split(node.right, key)
        _update(node)
        return node, right
    else:
        left, node.left = split(node.left, key)
        _update(node)
        return left, node

def merge(left, right):
    if not left or not right: return left or right
    if left.priority > right.priority:
        left.right = merge(left.right, right)
        _update(left)
        return left
    else:
        right.left = merge(left, right.left)
        _update(right)
        return right

class Treap:
    def __init__(self): self.root = None
    @property
    def size(self): return _size(self.root)

    def insert(self, key):
        l, r = split(self.root, key - 0.5)
        self.root = merge(merge(l, Node(key)), r)

    def delete(self, key):
        l, r = split(self.root, key - 0.5)
        _, r = split(r, key)
        self.root = merge(l, r)

    def find(self, key):
        n = self.root
        while n:
            if key == n.key: return True
            n = n.left if key < n.key else n.right
        return False

    def kth(self, k):
        n = self.root
        while n:
            ls = _size(n.left)
            if k == ls: return n.key
            elif k < ls: n = n.left
            else: k -= ls + 1; n = n.right
        return None

    def inorder(self):
        result = []
        def _io(n):
            if not n: return
            _io(n.left); result.append(n.key); _io(n.right)
        _io(self.root)
        return result

def main():
    t = Treap()
    for x in [5,2,8,1,4,7,9,3,6]:
        t.insert(x)
    print(f"Treap ({t.size} nodes): {t.inorder()}")
    print(f"3rd smallest (k=2): {t.kth(2)}")
    print(f"Find 7: {t.find(7)}, Find 10: {t.find(10)}")
    t.delete(5)
    print(f"After delete(5): {t.inorder()}")

if __name__ == "__main__":
    main()

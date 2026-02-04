class Tree_Node:
    def __init__(self, x):
        self.Data = x
        self.lchild = None
        self.rchild = None


def pre(root):
    if root is None:
        return
    print(root.Data)
    pre(root.lchild)
    pre(root.rchild)


def ino(root):
    if root is None:
        return
    ino(root.lchild)
    print(root.Data)
    ino(root.rchild)


def post(root):
    if root is None:
        return
    post(root.lchild)
    post(root.rchild)
    print(root.Data)


def count(root):
    if root is None:
        return 0
    return 1 + count(root.lchild) + count(root.rchild)


def count_leaves(root):
    if root is None:
        return 0
    if root.lchild is None and root.rchild is None:
        return 1
    return count_leaves(root.lchild) + count_leaves(root.rchild)


def search(root, t):
    if root is None:
        return False
    if root.Data == t:
        return True
    return search(root.lchild, t) or search(root.rchild, t)

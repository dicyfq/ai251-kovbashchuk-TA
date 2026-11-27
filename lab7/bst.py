# Варіант 13: реалізація бінарного дерева пошуку (BST)
DATA = [53, 5, 44, 47, 35, 83, 82, 85, 28]


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    """Вставка елемента у бінарне дерево пошуку."""
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root


def build_bst(arr):
    """Побудова BST із заданої послідовності ключів."""
    root = None
    for item in arr:
        root = insert(root, item)
    return root


def tree_height(node):
    """Обчислення висоти дерева (корінь має висоту 1)."""
    if node is None:
        return 0
    return 1 + max(tree_height(node.left), tree_height(node.right))


def inorder_traversal(node, res):
    """Симетричний обхід дерева (ліве піддерево -> корінь -> праве)."""
    if node is not None:
        inorder_traversal(node.left, res)
        res.append(node.key)
        inorder_traversal(node.right, res)


def preorder_traversal(node, res):
    """Прямий обхід дерева (корінь -> ліве піддерево -> праве)."""
    if node is not None:
        res.append(node.key)
        preorder_traversal(node.left, res)
        preorder_traversal(node.right, res)


def postorder_traversal(node, res):
    """Зворотний обхід дерева (ліве піддерево -> праве -> корінь)."""
    if node is not None:
        postorder_traversal(node.left, res)
        postorder_traversal(node.right, res)
        res.append(node.key)


def inorder_with_stack(root):
    """Симетричний обхід із фіксацією стану стека викликів."""
    rows = []
    stack = []
    out = []

    def dfs(node):
        if node is None:
            return
        stack.append(node.key)
        if node.left is None:
            rows.append((list(stack), node.key))
            out.append(node.key)
        else:
            rows.append((list(stack), None))
            dfs(node.left)
            rows.append((list(stack), node.key))
            out.append(node.key)
        if node.right is not None:
            dfs(node.right)
            rows.append((list(stack), None))
        stack.pop()

    dfs(root)
    return out, rows


def minimum(node):
    """Пошук вузла з мінімальним ключем у піддереві."""
    curr = node
    while curr.left is not None:
        curr = curr.left
    return curr


def delete(root, key):
    """Рекурсивне видалення вузла із бінарного дерева пошуку."""
    if root is None:
        return root
    if key < root.key:
        root.left = delete(root.left, key)
    elif key > root.key:
        root.right = delete(root.right, key)
    elif root.left is not None and root.right is not None:
        # Замінюємо найменшим елементом правого піддерева
        root.key = minimum(root.right).key
        root.right = delete(root.right, root.key)
    else:
        if root.left is not None:
            root = root.left
        elif root.right is not None:
            root = root.right
        else:
            root = None
    return root


def print_tree(node, indent="", tag="Корінь"):
    """Текстовий вивід структури дерева."""
    if node is None:
        return
    print(f"{indent}{tag}: {node.key}")
    if node.left is not None or node.right is not None:
        print_tree(node.left, indent + "  ", "L")
        print_tree(node.right, indent + "  ", "R")


if __name__ == "__main__":
    bst_root = build_bst(DATA)
    print("Вхідна послідовність (Варіант 13):", DATA)
    print("Висота BST:", tree_height(bst_root))

    ino, pre, post = [], [], []
    inorder_traversal(bst_root, ino)
    preorder_traversal(bst_root, pre)
    postorder_traversal(bst_root, post)

    print("Симетричний обхід (inorder):", ino)
    print("Прямий обхід (preorder):", pre)
    print("Зворотний обхід (postorder):", post)

    ino_s, stack_rows = inorder_with_stack(bst_root)
    max_depth = max(len(r[0]) for r in stack_rows)
    print(f"Ітерацій inorder: {len(stack_rows)}, "
          f"макс. глибина стека: {max_depth}")

    print("\n--- Видалення трьох кореневих елементів (83, 5, 53) ---")
    for k in [83, 5, 53]:
        bst_root = delete(bst_root, k)
        ino_d, pre_d = [], []
        inorder_traversal(bst_root, ino_d)
        preorder_traversal(bst_root, pre_d)
        print(f"Після видалення {k}:")
        print("  inorder :", ino_d)
        print("  preorder:", pre_d)

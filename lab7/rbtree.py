# Варіант 13: реалізація червоно-чорного дерева пошуку (RB-tree)
DATA = [53, 5, 44, 47, 35, 83, 82, 85, 28]


class RBNode:
    def __init__(self, key, color="R"):
        self.key = key
        self.color = color  # "R" - червоний, "B" - чорний
        self.left = None
        self.right = None
        self.parent = None


class RBTree:
    def __init__(self):
        self.NIL = RBNode(None, "B")
        self.NIL.left = self.NIL
        self.NIL.right = self.NIL
        self.NIL.parent = self.NIL
        self.root = self.NIL

    def left_rotate(self, x):
        """Лівий поворот навколо зв'язку x - x.right."""
        y = x.right
        x.right = y.left
        if y.left is not self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is self.NIL:
            self.root = y
        elif x is x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def right_rotate(self, y):
        """Правий поворот навколо зв'язку y - y.left."""
        x = y.left
        y.left = x.right
        if x.right is not self.NIL:
            x.right.parent = y
        x.parent = y.parent
        if y.parent is self.NIL:
            self.root = x
        elif y is y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x
        x.right = y
        y.parent = x

    def insert(self, key):
        """Стандартна вставка BST з подальшим балансуванням ЧЧД."""
        z = RBNode(key, "R")
        z.left = self.NIL
        z.right = self.NIL
        y = self.NIL
        x = self.root
        while x is not self.NIL:
            y = x
            x = x.left if z.key < x.key else x.right
        z.parent = y
        if y is self.NIL:
            self.root = z
        elif z.key < y.key:
            y.left = z
        else:
            y.right = z
        self._fix_insert(z)

    def _fix_insert(self, z):
        """Відновлення властивостей ЧЧД після вставки (випадки 1-3)."""
        while z.parent.color == "R":
            if z.parent is z.parent.parent.left:
                u = z.parent.parent.right
                if u.color == "R":
                    # Випадок 1: дядько червоний
                    z.parent.color = "B"
                    u.color = "B"
                    z.parent.parent.color = "R"
                    z = z.parent.parent
                else:
                    if z is z.parent.right:
                        # Випадок 3: кут, спочатку лівий поворот
                        z = z.parent
                        self.left_rotate(z)
                    # Випадок 2: пряма лінія, перефарбування та правий поворот
                    z.parent.color = "B"
                    z.parent.parent.color = "R"
                    self.right_rotate(z.parent.parent)
            else:
                u = z.parent.parent.left
                if u.color == "R":
                    z.parent.color = "B"
                    u.color = "B"
                    z.parent.parent.color = "R"
                    z = z.parent.parent
                else:
                    if z is z.parent.left:
                        z = z.parent
                        self.right_rotate(z)
                    z.parent.color = "B"
                    z.parent.parent.color = "R"
                    self.left_rotate(z.parent.parent)
        self.root.color = "B"

    def search(self, key):
        x = self.root
        while x is not self.NIL and x.key != key:
            x = x.left if key < x.key else x.right
        return x

    def minimum(self, x):
        while x.left is not self.NIL:
            x = x.left
        return x

    def transplant(self, u, v):
        if u.parent is self.NIL:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def delete(self, key):
        """Видалення вузла із ЧЧД з відновленням балансу."""
        z = self.search(key)
        if z is self.NIL:
            return
        y = z
        y_orig_color = y.color
        if z.left is self.NIL:
            x = z.right
            self.transplant(z, z.right)
        elif z.right is self.NIL:
            x = z.left
            self.transplant(z, z.left)
        else:
            y = self.minimum(z.right)
            y_orig_color = y.color
            x = y.right
            if y.parent is z:
                x.parent = y
            else:
                self.transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self.transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        if y_orig_color == "B":
            self._fix_delete(x)

    def _fix_delete(self, x):
        """Відновлення властивостей ЧЧД після видалення чорного вузла."""
        while x is not self.root and x.color == "B":
            if x is x.parent.left:
                w = x.parent.right
                if w.color == "R":
                    w.color = "B"
                    x.parent.color = "R"
                    self.left_rotate(x.parent)
                    w = x.parent.right
                if w.left.color == "B" and w.right.color == "B":
                    w.color = "R"
                    x = x.parent
                else:
                    if w.right.color == "B":
                        w.left.color = "B"
                        w.color = "R"
                        self.right_rotate(w)
                        w = x.parent.right
                    w.color = x.parent.color
                    x.parent.color = "B"
                    w.right.color = "B"
                    self.left_rotate(x.parent)
                    x = self.root
            else:
                w = x.parent.left
                if w.color == "R":
                    w.color = "B"
                    x.parent.color = "R"
                    self.right_rotate(x.parent)
                    w = x.parent.left
                if w.right.color == "B" and w.left.color == "B":
                    w.color = "R"
                    x = x.parent
                else:
                    if w.left.color == "B":
                        w.right.color = "B"
                        w.color = "R"
                        self.left_rotate(w)
                        w = x.parent.left
                    w.color = x.parent.color
                    x.parent.color = "B"
                    w.left.color = "B"
                    self.right_rotate(x.parent)
                    x = self.root
        x.color = "B"

    def height(self, node=None):
        if node is None:
            node = self.root
        if node is self.NIL:
            return 0
        return 1 + max(self.height(node.left), self.height(node.right))

    def black_height(self):
        """Чорна висота дерева без урахування фіктивних листків NIL."""
        def _bh(node):
            if node is self.NIL:
                return 0
            left_bh = _bh(node.left)
            right_bh = _bh(node.right)
            assert left_bh == right_bh, "Порушено чорну висоту!"
            if node.color == "R":
                assert node.left.color == "B" and node.right.color == "B"
            return left_bh + (1 if node.color == "B" else 0)

        assert self.root is self.NIL or self.root.color == "B"
        return _bh(self.root)

    def inorder(self, node=None, res=None):
        if res is None:
            res = []
            node = self.root
        if node is not self.NIL:
            self.inorder(node.left, res)
            res.append(node.key)
            self.inorder(node.right, res)
        return res

    def preorder(self, node=None, res=None, with_color=False):
        if res is None:
            res = []
            node = self.root
        if node is not self.NIL:
            val = self.format_node(node) if with_color else node.key
            res.append(val)
            self.preorder(node.left, res, with_color)
            self.preorder(node.right, res, with_color)
        return res

    def postorder(self, node=None, res=None):
        if res is None:
            res = []
            node = self.root
        if node is not self.NIL:
            self.postorder(node.left, res)
            self.postorder(node.right, res)
            res.append(node.key)
        return res

    def inorder_with_stack(self):
        """Симетричний обхід із фіксацією стану стека викликів."""
        rows = []
        stack = []
        out = []

        def dfs(node):
            if node is self.NIL:
                return
            stack.append(node.key)
            if node.left is self.NIL:
                rows.append((list(stack), node.key))
                out.append(node.key)
            else:
                rows.append((list(stack), None))
                dfs(node.left)
                rows.append((list(stack), node.key))
                out.append(node.key)
            if node.right is not self.NIL:
                dfs(node.right)
                rows.append((list(stack), None))
            stack.pop()

        dfs(self.root)
        return out, rows

    def format_node(self, node):
        return f"{node.key}({node.color})"


if __name__ == "__main__":
    rb = RBTree()
    for item in DATA:
        rb.insert(item)
        rb.black_height()

    print("Вхідна послідовність (Варіант 13):", DATA)
    print(f"Висота RB-tree: {rb.height()}, "
          f"чорна висота: {rb.black_height()}")
    print("Симетричний обхід (inorder):", rb.inorder())
    print("Прямий обхід (preorder):", rb.preorder())
    print("Зворотний обхід (postorder):", rb.postorder())
    print("Прямий (з кольорами):",
          ", ".join(rb.preorder(with_color=True)))

    ino_s, stack_rows = rb.inorder_with_stack()
    max_depth = max(len(r[0]) for r in stack_rows)
    print(f"Ітерацій inorder: {len(stack_rows)}, "
          f"макс. глибина стека: {max_depth}")

    print("\n--- Видалення трьох чорних елементів (47, 85, 44) ---")
    for k in [47, 85, 44]:
        rb.delete(k)
        bh = rb.black_height()
        print(f"Після видалення {k} (bh={bh}):")
        print("  preorder:", ", ".join(rb.preorder(with_color=True)))
        print("  inorder :", rb.inorder())

from node import Node

def simplify(node):
    if node is None:
        return None
    node.left = simplify(node.left)
    node.right = simplify(node.right)

    if (node.left is not None and node.right is not None and is_number(node.left) and is_number(node.right)):
        a = float(node.left.value)
        b = float(node.right.value)
        if node.value == "+":
            return Node(str(a + b))
        if node.value == "-":
            return Node(str(a - b))
        if node.value == "*":
            return Node(str(a * b))
        if node.value == "/":
            if b != 0:
                return Node(str(a / b))
        if node.value == "^":
            return Node(str(a ** b))
    if node.value == "*":
        if is_zero(node.left):
            return Node("0")
        if is_zero(node.right):
            return Node("0")
        if is_one(node.left):
            return node.right
        if is_one(node.right):
            return node.left

        if is_number(node.left) and node.right is not None and node.right.value == "*":
            if is_number(node.right.left):
                new_node = Node("*")
                new_node.left = Node(str(float(node.left.value) * float(node.right.left.value)))
                new_node.right = node.right.right
                return simplify(new_node)
            if is_number(node.right.right):
                new_node = Node("*")
                new_node.left = Node(str(float(node.left.value) * float(node.right.right.value)))
                new_node.right = node.right.left
                return simplify(new_node)

        if is_number(node.right) and node.left is not None and node.left.value == "*":
            if is_number(node.left.left):
                new_node = Node("*")
                new_node.left = Node(str(float(node.right.value) * float(node.left.left.value)))
                new_node.right = node.left.right
                return simplify(new_node)
            if is_number(node.left.right):
                new_node = Node("*")
                new_node.left = Node(str(float(node.right.value) * float(node.left.right.value)))
                new_node.right = node.left.left
                return simplify(new_node)
    if node.value == "+":
        if is_zero(node.left):
            return node.right
        if is_zero(node.right):
            return node.left
    if node.value == "-":
        if is_zero(node.right):
            return node.left
    if node.value == "/":
        if is_one(node.right):
            return node.left
        if is_zero(node.left):
            return Node("0")
    if node.value == "^":
        if is_one(node.right):
            return node.left
        if is_zero(node.right):
            return Node("1")
    return node

def is_number(node):
    try:
        float(node.value)
        return True
    except:
        return False

def is_zero(node):
    if node is None:
        return False
    try:
        return float(node.value) == 0
    except:
        return False

def is_one(node):
    if node is None:
        return False
    try:
        return float(node.value) == 1
    except:
        return False

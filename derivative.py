from node import Node
import math
CONSTANTS = {"pi", "e"}

def clone_tree(node):
    if node is None:
        return None
    new_node = Node(str(node.value))
    new_node.left = clone_tree(node.left)
    new_node.right = clone_tree(node.right)
    return new_node

def contains_x(node):
    if node is None:
        return False
    if node.value == "x":
        return True
    return contains_x(node.left) or contains_x(node.right)

def is_constant(node):
    if node is None:
        return False
    if node.value in CONSTANTS:
        return True
    try:
        float(node.value)
        return True
    except ValueError:
        return False
    
def is_e_node(node):
    if node is None:
        return False
    return node.value == "e"

def derivative(node):
    if node is None:
        return None

    # hằng số
    if is_constant(node):
        return Node("0")

    # x
    if node.value == "x":
        return Node("1")

    # cộng
    if node.value == "+":
        new_node = Node("+")
        new_node.left = derivative(node.left)
        new_node.right = derivative(node.right)
        return new_node

    # trừ
    if node.value == "-":
        new_node = Node("-")
        new_node.left = derivative(node.left)
        new_node.right = derivative(node.right)
        return new_node

    # nhân
    if node.value == "*":
        root = Node("+")
        left_part = Node("*")
        left_part.left = derivative(node.left)
        left_part.right = clone_tree(node.right)
        right_part = Node("*")
        right_part.left = clone_tree(node.left)
        right_part.right = derivative(node.right)
        root.left = left_part
        root.right = right_part
        return root

    # chia
    if node.value == "/":
        root = Node("/")
        numerator = Node("-")
        left_part = Node("*")
        left_part.left = derivative(node.left)
        left_part.right = clone_tree(node.right)
        right_part = Node("*")
        right_part.left = clone_tree(node.left)
        right_part.right = derivative(node.right)
        numerator.left = left_part
        numerator.right = right_part
        denominator = Node("^")
        denominator.left = clone_tree(node.right)
        denominator.right = Node("2")
        root.left = numerator
        root.right = denominator
        return root
    
    # lũy thừa và mũ
    if node.value == "^":
    # u^n
        if is_constant(node.right):
            if node.right.value == "pi":
                power = math.pi
            elif node.right.value == "e":
                power = math.e
            else:
                power = float(node.right.value)
            root = Node("*")
            coefficient = Node(str(power))
            second_part = Node("*")
            power_node = Node("^")
            power_node.left = clone_tree(node.left)
            power_node.right = Node(str(power - 1))
            second_part.left = power_node
            second_part.right = derivative(node.left)
            root.left = coefficient
            root.right = second_part
            return root
    # a^u
        if is_constant(node.left):
            if is_e_node(node.left):
                root = Node("*")
                root.left = clone_tree(node)
                root.right = derivative(node.right)
                return root
            root = Node("*")
            left = clone_tree(node)
            right = Node("*")
            ln_node = Node("ln")
            ln_node.right = clone_tree(node.left)
            right.left = ln_node
            right.right = derivative(node.right)
            root.left = left
            root.right = right
            return root
        raise NotImplementedError("Chỉ hỗ trợ đạo hàm u^n hoặc a^x")

    # căn
    if node.value == "sqrt":
        root = Node("/")
        root.left = derivative(node.right)
        denominator = Node("*")
        denominator.left = Node("2")
        sqrt_node = Node("sqrt")
        sqrt_node.right = clone_tree(node.right)
        denominator.right = sqrt_node
        root.right = denominator
        return root

    # sin(u)
    if node.value == "sin":
        root = Node("*")
        cos_node = Node("cos")
        cos_node.right = clone_tree(node.right)
        root.left = cos_node
        root.right = derivative(node.right)
        return root

    # cos(u)
    if node.value == "cos":
        root = Node("*")
        minus_one = Node("-1")
        right_part = Node("*")
        sin_node = Node("sin")
        sin_node.right = clone_tree(node.right)
        right_part.left = sin_node
        right_part.right = derivative(node.right)
        root.left = minus_one
        root.right = right_part
        return root

    # tan(u)
    if node.value == "tan":
        root = Node("/")
        root.left = derivative(node.right)
        denominator = Node("^")
        cos_node = Node("cos")
        cos_node.right = clone_tree(node.right)
        denominator.left = cos_node
        denominator.right = Node("2")
        root.right = denominator
        return root

    # log(u, a)
    if node.value == "log":
        if contains_x(node.right):
            raise NotImplementedError("Hiện chỉ hỗ trợ đạo hàm log(u, a) với cơ số a là hằng số")
        root = Node("/")
        root.left = derivative(node.left)
        denominator = Node("*")
        denominator.left = clone_tree(node.left)
        ln_base = Node("ln")
        ln_base.right = clone_tree(node.right)
        denominator.right = ln_base
        root.right = denominator
        return root

    # ln(u)
    if node.value == "ln":
        root = Node("/")
        root.left = derivative(node.right)
        root.right = clone_tree(node.right)
        return root

    raise NotImplementedError(f"Chưa hỗ trợ đạo hàm cho: {node.value}")
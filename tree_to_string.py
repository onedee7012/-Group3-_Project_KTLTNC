_FUNCTIONS = {"sin", "cos", "tan", "sqrt", "ln", "abs"}
_OPERATORS = {"+", "-", "*", "/", "^"}
_PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}

def _is_number(node):
    if node is None:
        return False
    try:
        float(node.value)
        return True
    except ValueError:
        return False

def _is_negative_one(node):
    return _is_number(node) and float(node.value) == -1

def _format_leaf(value):
    try:
        number = float(value)
        if abs(number - 2.718281828459045) < 1e-12:
            return "e"
        if abs(number - 3.141592653589793) < 1e-12:
            return "pi"
        if number.is_integer():
            return str(int(number))
        return str(number)
    except Exception:
        return str(value)

def _needs_parentheses(parent_op, child, is_right_child=False):
    if child is None or child.value not in _OPERATORS or parent_op not in _OPERATORS:
        return False
    child_prec = _PRECEDENCE[child.value]
    parent_prec = _PRECEDENCE[parent_op]
    if child_prec < parent_prec:
        return True
    if is_right_child:
        if parent_op == "-" and child.value in {"+", "-"}:
            return True
        if parent_op == "/" and child.value in {"+", "-", "*", "/"}:
            return True
        if parent_op == "^" and child.value in _OPERATORS:
            return True
    if not is_right_child and parent_op == "^" and child.value in _OPERATORS:
        return True
    return False

def tree_to_string(node):
    return _to_string(node)

def _to_string(node):
    if node is None:
        return ""
    if node.left is None and node.right is None:
        return _format_leaf(node.value)
    if node.value == "log":
        left = _to_string(node.left)
        right = _to_string(node.right)
        return f"log({left}, {right})"
    if node.value in _FUNCTIONS:
        return f"{node.value}({_to_string(node.right)})"
    if node.value in _OPERATORS:
        if node.value == "*" and _is_negative_one(node.left):
            right = _to_string(node.right)
            if node.right is not None and node.right.value in {"+", "-"}:
                right = f"({right})"
            return f"-{right}"
        if node.value == "*" and _is_negative_one(node.right):
            left = _to_string(node.left)
            if node.left is not None and node.left.value in {"+", "-"}:
                left = f"({left})"
            return f"-{left}"
        left = _to_string(node.left)
        right = _to_string(node.right)
        if _needs_parentheses(node.value, node.left, False):
            left = f"({left})"
        if _needs_parentheses(node.value, node.right, True):
            right = f"({right})"
        if node.value == "^":
            return f"{left}^{right}"
        return f"{left} {node.value} {right}"
    return str(node.value)
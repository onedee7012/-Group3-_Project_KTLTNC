from stack import Stack
from node import Node

OPERATORS = {"+", "-", "*", "/", "^"}
FUNCTIONS = {"sin", "cos", "tan", "log", "ln", "sqrt", "abs"}
CONSTANTS = {"pi", "e"}

def build_expression_tree(postfix):
    stack = Stack()
    for token in postfix:
        try:
            float(token)
            stack.push(Node(token))
            continue
        except:
            pass
        if token == "x" or token in CONSTANTS:
            stack.push(Node(token))
            continue
        if token == "log":
            if stack.is_empty():
                raise ValueError("Thiếu cơ số cho hàm log")
            right = stack.pop()
            if stack.is_empty():
                raise ValueError("Thiếu giá trị cho hàm log")
            left = stack.pop()
            node = Node("log")
            node.left = left
            node.right = right
            stack.push(node)
            continue
        elif token in FUNCTIONS:
            if stack.is_empty():
                raise ValueError("Thiếu đối số cho hàm")
            node = Node(token)
            node.right = stack.pop()
            stack.push(node)
            continue
        if token in OPERATORS:
            if stack.is_empty():
                raise ValueError("Thiếu toán hạng")
            right = stack.pop()
            if stack.is_empty():
                raise ValueError("Thiếu toán hạng")
            left = stack.pop()
            node = Node(token)
            node.left = left
            node.right = right
            stack.push(node)
            continue
        raise ValueError(f"Token không hợp lệ: {token}")
    if stack.is_empty():
        raise ValueError("Không tạo được cây")
    root = stack.pop()
    if not stack.is_empty():
        raise ValueError("Biểu thức không hợp lệ")
    return root
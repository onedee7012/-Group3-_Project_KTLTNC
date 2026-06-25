from stack import Stack

PRECEDENCE = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "^": 3,
    "sin": 4,
    "cos": 4,
    "tan": 4,
    "log": 4,
    "ln": 4,
    "sqrt": 4,
    "abs": 4,
}

FUNCTIONS = {"sin", "cos", "tan", "log", "ln", "sqrt", "abs"}
OPERATORS = {"+", "-", "*", "/", "^"}
RIGHT_ASSOCIATIVE = {"^"}
CONSTANTS = {"pi", "e"}

def is_number(token):
    try:
        float(token)
        return True
    except:
        return False

def is_variable(token):
    return token == "x" or token in CONSTANTS

def infix_to_postfix(tokens):
    output = []
    stack = Stack()

    for token in tokens:
        if is_number(token) or is_variable(token):
            output.append(token)
        elif token in FUNCTIONS:
            stack.push(token)
        elif token == "(":
            stack.push(token)
        elif token == ",":
            while not stack.is_empty() and stack.peek() != "(":
                output.append(stack.pop())
            if stack.is_empty():
                raise ValueError("Dấu phẩy không hợp lệ trong hàm log")
        elif token == ")":
            while not stack.is_empty() and stack.peek() != "(":
                output.append(stack.pop())
            if stack.is_empty():
                raise ValueError("Ngoặc không cân bằng")
            stack.pop()
            if not stack.is_empty() and stack.peek() in FUNCTIONS:
                output.append(stack.pop())

        elif token in OPERATORS:
            while (
                not stack.is_empty()
                and stack.peek() != "("
                and stack.peek() in PRECEDENCE
                and (
                    PRECEDENCE[stack.peek()] > PRECEDENCE[token]
                    or (PRECEDENCE[stack.peek()] == PRECEDENCE[token] and token not in RIGHT_ASSOCIATIVE)
                )
            ):
                output.append(stack.pop())
            stack.push(token)
        else:
            raise ValueError(f"Token không hợp lệ: {token}")

    while not stack.is_empty():
        if stack.peek() == "(":
            raise ValueError("Ngoặc không cân bằng")
        output.append(stack.pop())
    return output

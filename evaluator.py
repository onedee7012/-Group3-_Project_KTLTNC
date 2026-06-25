import math
ANGLE_MODE = "Degree"
EPSILON = 1e-12
CONSTANTS = {"pi": math.pi, "e": math.e}

def clean_number(value):
    if isinstance(value, float):
        if abs(value) < EPSILON:
            return 0.0
        nearest_integer = round(value)
        if abs(value - nearest_integer) < EPSILON:
            return float(nearest_integer)
    return value

def evaluate(node, x_value = None):
    if node is None:
        raise ValueError("Cây biểu thức rỗng")
    if node.value in CONSTANTS:
        return clean_number(CONSTANTS[node.value])
    
    # số
    try:
        return clean_number(float(node.value))
    except ValueError:
        pass

    # x
    if node.value == "x":
        if x_value is None:
            raise ValueError("Chưa nhập giá trị x")
        return clean_number(float(x_value))
    
    # sin
    if node.value == "sin":
        value = evaluate(node.right, x_value)
        if ANGLE_MODE == "Degree":
            return clean_number(math.sin(math.radians(value)))
        return clean_number(math.sin(value))
    
    # cos
    if node.value == "cos":
        value = evaluate(node.right, x_value)
        if ANGLE_MODE == "Degree":
            return clean_number(math.cos(math.radians(value)))
        return clean_number(math.cos(value))
    
    # tan
    if node.value == "tan":
        value = evaluate(node.right, x_value)
        if ANGLE_MODE == "Degree":
            return clean_number(math.tan(math.radians(value)))
        return clean_number(math.tan(value))
    
    # log
    if node.value == "log":
        value = evaluate(node.left, x_value)
        base = evaluate(node.right, x_value)
        if value <= 0:
            raise ValueError("log chỉ nhận số dương")
        if base <= 0 or base == 1:
            raise ValueError("Cơ số log phải > 0 và khác 1")
        return clean_number(math.log(value, base))
    
    # sqrt
    if node.value == "sqrt":
        value = evaluate(node.right, x_value)
        if value < 0:
            raise ValueError("sqrt không nhận số âm")
        return clean_number(math.sqrt(value))
    
    # abs  
    if node.value == "abs":
        value = evaluate(node.right, x_value)
        return clean_number(abs(value))
    
    # ln
    if node.value == "ln":
        value = evaluate(node.right, x_value)
        if value <= 0:
            raise ValueError("ln chỉ nhận số dương")
        return clean_number(math.log(value))

    left = evaluate(node.left, x_value)
    right = evaluate(node.right, x_value)

    # toán tử
    if node.value == "+":
        return clean_number(left + right)
    if node.value == "-":
        return clean_number(left - right)
    if node.value == "*":
        return clean_number(left * right)
    if node.value == "/":
        if right == 0:
            raise ZeroDivisionError("Không thể chia cho 0")
        return clean_number(left / right)
    if node.value == "^":
        return clean_number(left ** right)
    
    raise ValueError(f"Toán tử không hợp lệ: {node.value}")
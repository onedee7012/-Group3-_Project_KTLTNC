OPERATORS = {"+", "-", "*", "/", "^"}
FUNCTIONS = {"sin", "cos", "tan", "log", "ln", "sqrt", "abs"}

def _is_number(token):
    try:
        float(token)
        return True
    except (TypeError, ValueError):
        return False

def validate(tokens):
    if not tokens:
        raise ValueError("Biểu thức rỗng")
    if tokens[0] in {"*", "/", "^", ",", ")"}:
        raise ValueError("Biểu thức bắt đầu sai")
    if tokens[-1] in OPERATORS or tokens[-1] in {"(", ","}:
        raise ValueError("Biểu thức kết thúc sai")
    balance = 0

    for i, token in enumerate(tokens):
        prev = tokens[i - 1] if i > 0 else None
        nxt = tokens[i + 1] if i + 1 < len(tokens) else None
        if token == "(":
            balance += 1
        elif token == ")":
            balance -= 1
            if balance < 0:
                raise ValueError("Dấu ngoặc không hợp lệ")
        elif token == ",":
            inside_log = _comma_inside_log(tokens, i)
            if not inside_log and _is_number(prev) and _is_number(nxt):
                raise ValueError("Số thập phân phải dùng dấu chấm '.'")
            if not inside_log:
                raise ValueError("Dấu phẩy chỉ dùng trong hàm log(x, a)")
            if prev in {None, "(", ","}:
                raise ValueError("Trước dấu phẩy thiếu đối số")
            if nxt in {None, ")", ","}:
                raise ValueError("Sau dấu phẩy thiếu đối số")
        elif token in OPERATORS:
            if prev is None or prev in OPERATORS or prev in {"(", ","}:
                if token != "-":
                    raise ValueError("Toán tử không hợp lệ")
            if nxt is None or nxt in OPERATORS or nxt in {")", ","}:
                raise ValueError("Sau toán tử thiếu toán hạng")
        elif token in FUNCTIONS:
            if nxt != "(":
                raise ValueError(f"Hàm {token} phải có dấu ngoặc")
        if token == "(" and nxt in OPERATORS - {"-"}:
            raise ValueError("Sau dấu ( không được là toán tử")
    if balance != 0:
        raise ValueError("Ngoặc không cân bằng")
    _validate_log_arguments(tokens)

def _comma_inside_log(tokens, comma_index):
    depth = 0
    for i in range(comma_index - 1, -1, -1):
        if tokens[i] == ")":
            depth += 1
        elif tokens[i] == "(":
            if depth == 0:
                return i > 0 and tokens[i - 1] == "log"
            depth -= 1
    return False

def _validate_log_arguments(tokens):
    for i, token in enumerate(tokens):
        if token != "log":
            continue
        if i + 1 >= len(tokens) or tokens[i + 1] != "(":
            raise ValueError("Hàm log phải có dạng log(x, a)")
        depth = 0
        comma_count = 0
        found_close = False
        for j in range(i + 1, len(tokens)):
            current = tokens[j]
            if current == "(":
                depth += 1
            elif current == ")":
                depth -= 1
                if depth == 0:
                    found_close = True
                    break
            elif current == "," and depth == 1:
                comma_count += 1
        if not found_close:
            raise ValueError("Hàm log thiếu dấu ngoặc đóng")
        if comma_count != 1:
            raise ValueError("Hàm log phải có đúng 2 đối số: log(x, a)")
import math

FUNCTIONS = {"sin", "cos", "tan", "log", "sqrt", "abs", "ln"}
CONSTANTS = {"pi": math.pi, "e": math.e}

def is_number(token):
    try:
        float(token)
        return True
    except:
        return False

def tokenize(expression):
    tokens = []
    i = 0
    while i < len(expression):
        ch = expression[i]
        if ch.isspace():
            i += 1
            continue
        if ch.isdigit() or ch == ".":
            if (len(tokens) > 0 and (tokens[-1] == "x" or tokens[-1] == ")")):
                tokens.append("*")
            number = ""
            while (i < len(expression) and (expression[i].isdigit() or expression[i] == ".")):
                number += expression[i]
                i += 1
            tokens.append(number)
            continue
        if ch.isalpha():
            if (len(tokens) > 0 and (is_number(tokens[-1]) or tokens[-1] == "x" or tokens[-1] == ")")):
                tokens.append("*")
            word = ""
            while (i < len(expression) and expression[i].isalpha()):
                word += expression[i]
                i += 1
            word = word.lower()
            if word == "x":
                tokens.append(word)
                continue
            if word in CONSTANTS:
                tokens.append(word)
                continue
            if word in FUNCTIONS:
                tokens.append(word)
                continue
            raise ValueError(f"Hàm không hợp lệ: {word}")
        if ch == "-":
            if len(tokens) == 0 or tokens[-1] in ["+", "-", "*", "/", "^", "("]:
                if i + 1 < len(expression) and (expression[i + 1].isdigit() or expression[i + 1] == "."):
                    number = "-"
                    i += 1
                    while i < len(expression) and (expression[i].isdigit() or expression[i] == "."):
                        number += expression[i]
                        i += 1
                    tokens.append(number)
                    continue
                tokens.append("-1")
                tokens.append("*")
                i += 1
                continue
        if ch in "+-*/^,":
            tokens.append(ch)
            i += 1
            continue
        if ch == "(":
            # nhân ngầm
            if (len(tokens) > 0 and (is_number(tokens[-1]) or tokens[-1] == "x" or tokens[-1] == ")")):
                tokens.append("*")
            tokens.append("(")
            i += 1
            continue
        if ch == ")":
            tokens.append(")")
            i += 1
            continue
        raise ValueError(f"Ký tự không hợp lệ: {ch}")
    return tokens

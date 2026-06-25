import math
import numpy as np
import matplotlib.pyplot as plt
import evaluator
from evaluator import evaluate

def contains_trig_function(node):
    if node is None:
        return False
    if str(node.value).lower() in ("sin", "cos", "tan"):
        return True
    return contains_trig_function(node.left) or contains_trig_function(node.right)

def plot_graph(root, x_min=None, x_max=None):
    has_trig = contains_trig_function(root)
    if x_min is None or x_max is None:
        if evaluator.ANGLE_MODE == "Degree" and has_trig:
            x_min, x_max = -360, 360
        else:
            x_min, x_max = -10, 10
    x_values = np.linspace(x_min, x_max, 2000)
    y_values = []

    for x in x_values:
        try:
            y = evaluate(root, x)
            if not math.isfinite(y) or abs(y) > 1e4:
                y_values.append(np.nan)
            else:
                y_values.append(y)
        except Exception:
            y_values.append(np.nan)

    plt.figure(figsize=(10, 6))
    plt.plot(x_values, y_values, linewidth=2)
    plt.axhline(y=0, color="black")
    plt.axvline(x=0, color="black")
    plt.grid(True)

    if evaluator.ANGLE_MODE == "Degree" and has_trig:
        plt.xlabel("x (degree)")
        plt.title("Function Graph - DEG mode")
    else:
        plt.xlabel("x")
        plt.title("Function Graph - RAD mode" if has_trig else "Function Graph")

    plt.ylabel("y")
    plt.show()

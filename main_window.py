from PyQt6 import uic
from PyQt6.QtCore import QEvent
from pathlib import Path
from PyQt6.QtWidgets import (QMainWindow, QMessageBox, QGraphicsScene, QFileDialog, QTreeWidgetItem, QPushButton, QLabel, QLineEdit)
import evaluator
from tokenizer import tokenize
from syntax_checker import validate
from shunting_yard import (infix_to_postfix)
from expression_tree import (build_expression_tree)
from evaluator import evaluate
from derivative import derivative
from tree_to_string import (tree_to_string)
from tree_visualizer import (draw_tree)
from graph_plotter import (plot_graph)
from history_manager import (HistoryManager)
from simplifier import simplify

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(Path(__file__).with_name("main.ui")), self)
        self.txtExpression = self.lineEdit
        self.txtXValue = self.lineEdit_2
        self.lblResult = self.label_5
        self.graphicsView = self.tree_canvas
        self.btnCalculate = self.btn_action
        self.btnGraph = self.btn_plot
        self.btnDerivative = self.btn_dao_ham
        self.listHistory = self.table
        self.activeInput = self.txtExpression
        self.txtExpression.installEventFilter(self)
        self.txtXValue.installEventFilter(self)
        self.angle_mode = evaluator.ANGLE_MODE
        self.setup_angle_mode_buttons()
        self.root = None
        self.scene = QGraphicsScene()
        self.graphicsView.setScene(self.scene)
        self.btnCalculate.clicked.connect(self.calculate)
        self.btnDerivative.clicked.connect(self.show_derivative)
        self.btnGraph.clicked.connect(self.show_graph)

        if hasattr(self, "btn_tab_tree") and hasattr(self, "btn_tab_hist") and hasattr(self, "stackedWidget"):
            self.btn_tab_tree.clicked.connect(lambda: self.switch_tab(0))
            self.btn_tab_hist.clicked.connect(lambda: self.switch_tab(1))
        if hasattr(self, "btnDerivativeGraph"):
            self.btnDerivativeGraph.clicked.connect(self.show_derivative_graph)
        if hasattr(self, "cmbAngleMode"):
            self.cmbAngleMode.currentTextChanged.connect(self.change_angle_mode)
        if hasattr(self, "btnExportHistory"):
            self.btnExportHistory.clicked.connect(self.export_history)
        if hasattr(self, "btnClearHistory"):
            self.btnClearHistory.clicked.connect(self.clear_history)
        self.setup_keypad()
        self.load_history()

    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.FocusIn and obj in (self.txtExpression, self.txtXValue):
            self.activeInput = obj
        return super().eventFilter(obj, event)

    def clear_all_fields(self):
        self.txtExpression.clear()
        self.txtXValue.clear()
        self.lblResult.clear()
        self.root = None
        if hasattr(self, "scene"):
            self.scene.clear()
        if hasattr(self, "txtTokens"):
            self.txtTokens.clear()
        if hasattr(self, "txtPostfix"):
            self.txtPostfix.clear()
        self.setWindowTitle("Expression Calculator")

    def backspace_active_field(self):
        target = getattr(self, "activeInput", self.txtExpression)
        target.backspace()

    def setup_angle_mode_buttons(self):
        """Thêm cụm nút chuyển chế độ góc DEG/RAD vào giao diện nếu file .ui chưa có."""
        self.btnDeg = getattr(self, "btnDeg", None)
        self.btnRad = getattr(self, "btnRad", None)

        if self.btnDeg is None or self.btnRad is None:
            label = QLabel("CHẾ ĐỘ GÓC")
            label.setStyleSheet("color: #94A3B8; font-weight: bold;")
            self.btnDeg = QPushButton("DEG (°)")
            self.btnDeg.setObjectName("btnDeg")
            self.btnRad = QPushButton("RAD (rad)")
            self.btnRad.setObjectName("btnRad")
            from PyQt6.QtWidgets import QHBoxLayout
            mode_layout = QHBoxLayout()
            mode_layout.setSpacing(10)
            mode_layout.addWidget(self.btnDeg)
            mode_layout.addWidget(self.btnRad)
            left_layout = self.lineEdit_2.parentWidget().layout()
            left_layout.insertWidget(4, label)
            left_layout.insertLayout(5, mode_layout)

        self.btnDeg.clicked.connect(lambda: self.change_angle_mode("Degree"))
        self.btnRad.clicked.connect(lambda: self.change_angle_mode("Radian"))
        self.update_angle_buttons()

    def update_angle_buttons(self):
        active = """QPushButton { background-color: #10B981; color: #0F172A; font-family: 'Segoe UI'; font-size: 10pt; font-weight: bold; padding: 6px 8px; border: 1px solid #34D399; border-radius: 0px; }"""
        inactive = """QPushButton { background-color: #334155; color: #F8FAFC; font-family: 'Segoe UI'; font-size: 10pt; font-weight: bold; padding: 6px 8px; border: 1px solid #475569; border-radius: 0px; }"""
        self.btnDeg.setStyleSheet(active if evaluator.ANGLE_MODE == "Degree" else inactive)
        self.btnRad.setStyleSheet(active if evaluator.ANGLE_MODE == "Radian" else inactive)
        self.statusBar().showMessage(f"Chế độ góc hiện tại: {'DEG (°)' if evaluator.ANGLE_MODE == 'Degree' else 'RAD (rad)'}")

    def load_history(self):
        self.listHistory.clear()
        for i, item in enumerate(HistoryManager.load(), start=1):
            text = item.strip()
            parts = text.split("|")
            if len(parts) == 3:
                expr = parts[0].strip()
                x_value = parts[1].strip()
                result = parts[2].strip()
            else:
                expr = text
                x_value = ""
                result = ""
            self.listHistory.addTopLevelItem(QTreeWidgetItem([str(i), expr, x_value, result, "Thành công"]))

    def export_history(self):
        try:
            HistoryManager.export_csv()
            QMessageBox.information(self, "Export", "Đã xuất history.csv")
        except Exception as e:
            QMessageBox.warning(self, "Export Error", str(e))
    
    def clear_history(self):
        try:
            HistoryManager.clear()
            self.load_history()
            QMessageBox.information(self, "History", "Đã xóa lịch sử")
        except Exception as e:
            QMessageBox.warning(self, "History Error", str(e))

    def switch_tab(self, index):
        self.stackedWidget.setCurrentIndex(index)
        active_style = """QPushButton {
    background-color: #1E293B; 
    color: #F8FAFC; 
    font-family: 'Segoe UI';
    font-size: 10pt;
    font-weight: bold;
    border: none;
    padding: 6px 12px;
}"""
        inactive_style = """QPushButton {
    background-color: #0F172A; 
    color: #94A3B8; 
    font-family: 'Segoe UI';
    font-size: 10pt;
    font-weight: bold;
    border: none;
    padding: 6px 12px;
}"""
        self.btn_tab_tree.setStyleSheet(active_style if index == 0 else inactive_style)
        self.btn_tab_hist.setStyleSheet(active_style if index == 1 else inactive_style)

    def parse_expression_tree(self):
        expression = self.txtExpression.text().strip()
        if not expression:
            raise ValueError("Vui lòng nhập biểu thức")
        tokens = tokenize(expression)
        validate(tokens)
        postfix = infix_to_postfix(tokens)
        self.root = build_expression_tree(postfix)
        return expression, tokens, postfix, self.root
    
    def parse_x_value(self):
        text = self.txtXValue.text().strip()
        if not text:
            return None
        tokens = tokenize(text)
        validate(tokens)
        postfix = infix_to_postfix(tokens)
        root = build_expression_tree(postfix)
        return evaluate(root, None)

    def calculate(self): 
        try:
            expression, tokens, postfix, root = self.parse_expression_tree()
            x_value = self.parse_x_value()
            result = evaluate(root, x_value)
            self.lblResult.setText(str(result))
            if hasattr(self, "txtTokens"):
                self.txtTokens.setPlainText(str(tokens))
            if hasattr(self, "txtPostfix"):
                self.txtPostfix.setPlainText(str(postfix))
            x_text = ""
            if "x" in expression.lower():
                x_text = self.txtXValue.text().strip()
            HistoryManager.save(expression, result, x_text)
            self.load_history()
            self.scene.clear()
            draw_tree(self.scene, self.root, 500, 20)
            self.setWindowTitle(f"Expression Calculator - Result: {result}")
        except ZeroDivisionError as e:
            QMessageBox.warning(self, "Math Error", str(e))
        except ValueError as e:
            QMessageBox.warning(self, "Syntax Error", str(e))
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def show_graph(self):
        try:
            expression, tokens, postfix, root = self.parse_expression_tree()
            self.root = root
            if hasattr(self, "txtTokens"):
                self.txtTokens.setPlainText(str(tokens))
            if hasattr(self, "txtPostfix"):
                self.txtPostfix.setPlainText(str(postfix))
            self.scene.clear()
            draw_tree(self.scene, self.root, 500, 20)
            plot_graph(self.root)
            self.setWindowTitle(f"Expression Calculator - Graph: {expression}")
        except Exception as e:
            QMessageBox.warning(self, "Graph Error", str(e))

    def show_derivative(self):
        try:
            expression, tokens, postfix, root = self.parse_expression_tree()
            derivative_tree = derivative(root)
            derivative_tree = simplify(derivative_tree)
            formula = tree_to_string(derivative_tree)
            self.lblResult.setText(f"Đạo hàm: {formula}")
            if hasattr(self, "txtTokens"):
                self.txtTokens.setPlainText(str(tokens))
            if hasattr(self, "txtPostfix"):
                self.txtPostfix.setPlainText(str(postfix))
            self.scene.clear()
            draw_tree(self.scene, root, 500, 20)
            self.setWindowTitle(f"Expression Calculator - Derivative: {formula}")
        except Exception as e:
            QMessageBox.warning(self, "Derivative Error", str(e))

    def show_derivative_graph(self):
        try:
            expression, tokens, postfix, root = self.parse_expression_tree()
            derivative_root = derivative(root)
            derivative_root = simplify(derivative_root)
            plot_graph(derivative_root)
        except Exception as e:
            QMessageBox.warning(self, "Derivative Graph Error", str(e))

    def change_angle_mode(self, mode):
        text = str(mode).strip().lower()
        if text.startswith("rad"):
            evaluator.ANGLE_MODE = "Radian"
        else:
            evaluator.ANGLE_MODE = "Degree"
        self.angle_mode = evaluator.ANGLE_MODE
        if hasattr(self, "update_angle_buttons"):
            self.update_angle_buttons()

def _mw_setup_keypad(self):
    for btn in self.findChildren(type(self.btn_action)):
        if btn.objectName().startswith(("btn_num", "btn_op", "btn_func")):
            btn.clicked.connect(lambda checked=False, b=btn: self.insert_text(b.text()))
    if hasattr(self, "btn_danger"):
        self.btn_danger.clicked.connect(self.clear_all_fields)
    if hasattr(self, "btn_danger_2"):
        self.btn_danger_2.clicked.connect(self.backspace_active_field)

def _mw_insert_text(self, text):
    raw_text = str(text).strip()
    normalized = raw_text.lower()
    mapping = {"×": "*", "÷": "/", "π": "pi", "sqrt": "sqrt", "log": "log"}
    text = mapping.get(normalized, mapping.get(raw_text, raw_text))
    target = getattr(self, "activeInput", self.txtExpression)
    if text in {"sin", "cos", "tan", "sqrt", "ln", "log", "abs"}:
        text += "("
    target.insert(text)
    target.setFocus()

MainWindow.setup_keypad = _mw_setup_keypad
MainWindow.insert_text = _mw_insert_text

from PyQt6.QtWidgets import (QGraphicsEllipseItem, QGraphicsTextItem, QGraphicsLineItem)
from PyQt6.QtGui import (QColor, QBrush, QPen)

def draw_tree(scene, node, x, y, offset=120):
    if node is None:
        return
    
    radius = 45
    circle = QGraphicsEllipseItem(x, y, radius, radius)
    circle.setBrush(QBrush(QColor("#3498db")))
    circle.setPen(QPen(QColor("black"), 2))
    scene.addItem(circle)
    text = QGraphicsTextItem(str(node.value))
    text.setDefaultTextColor(QColor("white"))
    text.setPos(x + 12, y + 10)
    scene.addItem(text)

    if node.left:
        scene.addItem(QGraphicsLineItem(x + radius / 2, y + radius, x - offset + radius / 2, y + 100))
        draw_tree(scene, node.left, x - offset, y + 100, max(offset // 2, 40))

    if node.right:
        scene.addItem(QGraphicsLineItem(x + radius / 2, y + radius, x + offset + radius / 2, y + 100))
        draw_tree(scene, node.right, x + offset, y + 100, max(offset // 2, 40))

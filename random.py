from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QLineEdit, QLabel, QPushButton
import random

app = QApplication([])

window = QWidget()
window.setWindowTitle('Рандомайзер')
window.resize(500, 400)

window.setStyleSheet("""
    QWidget {
        background-color: #f2f6ff;
        font-family: Arial;
        font-size: 14px;
    }

    QLineEdit {
        background-color: white;
        border: 2px solid #8aaae5;
        border-radius: 8px;
        padding: 8px;
    }

    QListWidget {
        background-color: white;
        border: 2px solid #8aaae5;
        border-radius: 8px;
        padding: 5px;
    }

    QPushButton {
        background-color: #4f7cff;
        color: white;
        border-radius: 8px;
        padding: 8px;
        font-weight: bold;
    }

    QPushButton:hover {
        background-color: #345dd8;
    }

    QLabel {
        font-size: 16px;
        font-weight: bold;
        color: #1f2d5a;
    }
""")

layout = QVBoxLayout()

title = QLabel('🎲 Рандомайзер')
input_name = QLineEdit()
input_name.setPlaceholderText('Введите имя участника')

list_names = QListWidget()

add_button = QPushButton('Добавить')
delete_button = QPushButton('Удалить')
winner_button = QPushButton('Выбрать победителя')

result = QLabel('Победитель: ')

buttons = QHBoxLayout()
buttons.addWidget(add_button)
buttons.addWidget(delete_button)
buttons.addWidget(winner_button)

layout.addWidget(title)
layout.addWidget(input_name)
layout.addWidget(list_names)
layout.addLayout(buttons)
layout.addWidget(result)

window.setLayout(layout)


def add_name():
    name = input_name.text()
    if name != '':
        list_names.addItem(name)
        input_name.clear()


def delete_name():
    row = list_names.currentRow()
    if row >= 0:
        list_names.takeItem(row)


def choose_winner():
    names = []
    for i in range(list_names.count()):
        names.append(list_names.item(i).text())

    if len(names) > 0:
        winner = random.choice(names)
        result.setText('Победитель: ' + winner)


add_button.clicked.connect(add_name)
delete_button.clicked.connect(delete_name)
winner_button.clicked.connect(choose_winner)

window.show()
app.exec()
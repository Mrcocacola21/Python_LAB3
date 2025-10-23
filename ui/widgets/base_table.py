from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QHBoxLayout, QPushButton, QMessageBox, QAbstractItemView
)
from PyQt5.QtCore import Qt  

class BaseTableWidget(QWidget):
    def __init__(self, table_name, columns, fetch_function, parent=None):
        super().__init__(parent)
        self.table_name = table_name
        self.columns = columns
        self.fetch_function = fetch_function

        self._btn_add = None
        self._btn_edit = None
        self._btn_delete = None

        # Основний layout
        self.layout = QVBoxLayout(self)
        self.setLayout(self.layout)

        # Таблиця
        self.table = QTableWidget()
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)      # 🔒 заборона редагування
        self.table.setSelectionMode(QAbstractItemView.NoSelection)        # 🔒 заборона виділення
        self.layout.addWidget(self.table)

        # Кнопки
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_edit)
        btn_layout.addWidget(self.btn_delete)
        self.layout.addLayout(btn_layout)

        # Підключення сигналів
        self.btn_add.clicked.connect(self.add_record)
        self.btn_edit.clicked.connect(self.edit_record)
        self.btn_delete.clicked.connect(self.delete_record)

        # Завантаження даних
        self.load_data()

    # --------------------------
    # Властивості кнопок через @property
    # --------------------------
    @property
    def btn_add(self):
        if self._btn_add is None:
            self._btn_add = QPushButton("Додати")
        return self._btn_add

    @property
    def btn_edit(self):
        if self._btn_edit is None:
            self._btn_edit = QPushButton("Редагувати")
        return self._btn_edit

    @property
    def btn_delete(self):
        if self._btn_delete is None:
            self._btn_delete = QPushButton("Видалити")
        return self._btn_delete

    # --------------------------
    # Завантаження даних у таблицю
    # --------------------------
    def load_data(self):
        try:
            data = self.fetch_function()
            self.table.setColumnCount(len(self.columns))
            self.table.setHorizontalHeaderLabels(self.columns)
            self.table.setRowCount(len(data))

            for row_idx, row_data in enumerate(data):
                for col_idx, value in enumerate(row_data[1:]):  # пропускаємо ID
                    item = QTableWidgetItem(str(value))
                    item.setFlags(item.flags() & ~Qt.ItemIsSelectable)  # 🔒 робимо item неможливим для виділення
                    self.table.setItem(row_idx, col_idx, item)
        except Exception as e:
            QMessageBox.warning(self, "Помилка завантаження", str(e))

    # --------------------------
    # Заглушки для CRUD
    # --------------------------
    def add_record(self):
        QMessageBox.information(self, "Додати", f"Додати запис у {self.table_name}")

    def edit_record(self):
        QMessageBox.information(self, "Редагувати", f"Редагувати запис у {self.table_name}")

    def delete_record(self):
        QMessageBox.information(self, "Видалити", f"Видалити запис з {self.table_name}")

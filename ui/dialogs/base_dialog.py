from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout,
    QPushButton, QLineEdit, QLabel
)
from PyQt5.QtCore import Qt


class BaseDialog(QDialog):
    """Базовий клас для діалогових вікон додавання/редагування записів."""

    def __init__(self, title: str, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setModal(True)
        self.setFixedWidth(400)

        # Основний layout
        self.layout = QVBoxLayout(self)

        # Поля зберігаємо у словнику для зручності
        self.fields = {}

        # Кнопки OK / Cancel
        self._btn_ok = None
        self._btn_cancel = None
        self._create_buttons()

    # --------------------------
    # Властивості кнопок через @property
    # --------------------------
    @property
    def btn_ok(self):
        if self._btn_ok is None:
            self._btn_ok = QPushButton("OK")
            self._btn_ok.clicked.connect(self.accept)
        return self._btn_ok

    @property
    def btn_cancel(self):
        if self._btn_cancel is None:
            self._btn_cancel = QPushButton("Скасувати")
            self._btn_cancel.clicked.connect(self.reject)
        return self._btn_cancel

    # --------------------------
    # Метод для створення кнопок
    # --------------------------
    def _create_buttons(self):
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.btn_ok)
        button_layout.addWidget(self.btn_cancel)
        self.layout.addLayout(button_layout)

    # --------------------------
    # Метод для створення поля
    # --------------------------
    def add_field(self, label_text: str, field_name: str, default_value: str = ""):
        """Додає підпис і текстове поле до форми."""
        label = QLabel(label_text)
        edit = QLineEdit()
        edit.setText(default_value)
        edit.setPlaceholderText(label_text)
        edit.setClearButtonEnabled(True)

        # Зберігаємо посилання в словнику
        self.fields[field_name] = edit

        # Додаємо до layout
        field_layout = QVBoxLayout()
        field_layout.addWidget(label)
        field_layout.addWidget(edit)
        self.layout.insertLayout(self.layout.count() - 1, field_layout)  # перед кнопками

    # --------------------------
    # Отримання даних з усіх полів
    # --------------------------
    def get_data(self) -> dict:
        """Повертає словник {назва_поля: значення}."""
        return {name: field.text().strip() for name, field in self.fields.items()}

    # --------------------------
    # Заповнення полів існуючими даними
    # --------------------------
    def set_data(self, data: list | dict):
        """Приймає список або словник і заповнює поля."""
        if isinstance(data, dict):
            for key, value in data.items():
                if key in self.fields:
                    self.fields[key].setText(str(value))
        elif isinstance(data, (list, tuple)):
            for key, value in zip(self.fields.keys(), data):
                self.fields[key].setText(str(value))

    # --------------------------
    # Утиліта для очищення всіх полів
    # --------------------------
    def clear_fields(self):
        for field in self.fields.values():
            field.clear()

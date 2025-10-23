from PyQt5.QtWidgets import QFormLayout, QLineEdit
from .base_dialog import BaseDialog

class ViolationDialog(BaseDialog):
    def __init__(self, parent=None, data=None):
        super().__init__("Додати / Редагувати вид порушення", parent)
        self.data = data
        self._init_ui()

    def _init_ui(self):
        form_layout = QFormLayout()

        self._violation_type_field = QLineEdit()
        self._fine_field = QLineEdit()

        form_layout.addRow("Вид порушення:", self._violation_type_field)
        form_layout.addRow("Розмір штрафу:", self._fine_field)

        # Заповнюємо дані, якщо редагуємо
        if self.data:
            self._violation_type_field.setText(self.data.get("violation_type", ""))
            self._fine_field.setText(str(self.data.get("fine", "")))

        self.layout.insertLayout(self.layout.count()-1, form_layout)  # перед кнопками

    @property
    def violation_type(self):
        return self._violation_type_field.text().strip()

    @property
    def fine(self):
        try:
            return float(self._fine_field.text().strip())
        except ValueError:
            return 0

    def get_data(self):
        """Повертає словник для БД"""
        return {
            "violation_type": self.violation_type,
            "fine": self.fine
        }

from PyQt5.QtWidgets import QFormLayout, QComboBox, QDateEdit, QLineEdit
from PyQt5.QtCore import QDate
from .base_dialog import BaseDialog

class FactsDialog(BaseDialog):
    def __init__(self, parent=None, data=None, cars=None, violations=None):
        super().__init__("Додати / Редагувати факт порушення", parent)
        self.data = data
        self.cars = cars or []
        self.violations = violations or []
        self._init_ui()

    def _init_ui(self):
        layout = QFormLayout()

        self._car_field = QComboBox()
        self._car_field.addItems([c["plate"] for c in self.cars])

        self._violation_field = QComboBox()
        self._violation_field.addItems([v["name"] for v in self.violations])

        self._date_field = QDateEdit()
        self._date_field.setCalendarPopup(True)
        self._date_field.setDate(QDate.currentDate())

        self._owner_field = QLineEdit()

        layout.addRow("Автомобіль:", self._car_field)
        layout.addRow("Порушення:", self._violation_field)
        layout.addRow("Дата:", self._date_field)
        layout.addRow("Ім’я водія:", self._owner_field)

        if self.data:
            if "car" in self.data:
                index = self._car_field.findText(self.data["car"])
                if index >= 0:
                    self._car_field.setCurrentIndex(index)

            if "violation" in self.data:
                index = self._violation_field.findText(self.data["violation"])
                if index >= 0:
                    self._violation_field.setCurrentIndex(index)

            if "date" in self.data:
                self._date_field.setDate(QDate.fromString(self.data["date"], "yyyy-MM-dd"))

            self._owner_field.setText(self.data.get("owner_name", ""))

        self.layout.addLayout(layout)

    @property
    def car(self):
        return self._car_field.currentText()

    @property
    def violation(self):
        return self._violation_field.currentText()

    @property
    def fine(self):
        idx = self._violation_field.currentIndex()
        if 0 <= idx < len(self.violations):
            return self.violations[idx].get("fine", 0)
        return 0

    @property
    def date(self):
        return self._date_field.date().toString("yyyy-MM-dd")

    @property
    def owner_name(self):
        return self._owner_field.text().strip()

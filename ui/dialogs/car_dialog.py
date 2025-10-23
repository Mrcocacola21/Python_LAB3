from PyQt5.QtWidgets import QFormLayout, QLineEdit
from .base_dialog import BaseDialog

class CarDialog(BaseDialog):
    def __init__(self, parent=None, data=None):
        super().__init__("Додати / Редагувати автомобіль", parent)
        self.data = data
        self._init_ui()

    def _init_ui(self):
        form_layout = QFormLayout()

        self._model_field = QLineEdit()
        self._year_field = QLineEdit()
        self._plate_field = QLineEdit()
        self._insurance_field = QLineEdit()
        self._owner_name_field = QLineEdit()
        self._owner_passport_field = QLineEdit()

        form_layout.addRow("Модель:", self._model_field)
        form_layout.addRow("Рік випуску:", self._year_field)
        form_layout.addRow("Держ. номер:", self._plate_field)
        form_layout.addRow("Страхова вартість:", self._insurance_field)
        form_layout.addRow("ПІБ власника:", self._owner_name_field)
        form_layout.addRow("Дані паспорта власника:", self._owner_passport_field)

        # Заповнюємо дані, якщо редагуємо
        if self.data:
            self._model_field.setText(self.data.get("model", ""))
            self._year_field.setText(str(self.data.get("year", "")))
            self._plate_field.setText(self.data.get("plate", ""))
            self._insurance_field.setText(str(self.data.get("insurance_value", "")))
            self._owner_name_field.setText(self.data.get("owner_name", ""))
            self._owner_passport_field.setText(self.data.get("owner_passport", ""))

        # Додаємо форму у головний layout
        self.layout.insertLayout(self.layout.count()-1, form_layout)  # перед кнопками

    # Властивості для зручного отримання даних
    @property
    def model(self):
        return self._model_field.text().strip()

    @property
    def year(self):
        return self._year_field.text().strip()

    @property
    def plate(self):
        return self._plate_field.text().strip()

    @property
    def insurance_value(self):
        try:
            return float(self._insurance_field.text().strip())
        except ValueError:
            return 0

    @property
    def owner_name(self):
        return self._owner_name_field.text().strip()

    @property
    def owner_passport(self):
        return self._owner_passport_field.text().strip()

    def get_data(self):
        """Повертає словник з усіма полями для БД"""
        return {
            "model": self.model,
            "year": self.year,
            "plate": self.plate,
            "insurance_value": self.insurance_value,
            "owner_name": self.owner_name,
            "owner_passport": self.owner_passport
        }

from PyQt5.QtWidgets import QMessageBox
from ui.widgets.base_table import BaseTableWidget
from database import db_manager
from ui.dialogs.car_dialog import CarDialog

class CarWidget(BaseTableWidget):
    def __init__(self, parent=None):
        columns = [
            "Модель", "Рік випуску", "Держ. номер",
            "Страхова вартість", "ПІБ власника", "Дані паспорта власника"
        ]
        super().__init__("Автомобілі", columns, db_manager.fetch_all_cars, parent)

        self.dialog = None
        self.selected_row = -1
        self.current_car_id = None

    def add_record(self):
        self.dialog = CarDialog(self)
        if self.dialog.exec_():
            car_data = self.dialog.get_data()
            try:
                db_manager.add_car(car_data)
                self.load_data()
            except Exception as e:
                QMessageBox.warning(self, "Помилка додавання", str(e))

    def edit_record(self):
        self.selected_row = self.table.currentRow()
        if self.selected_row < 0:
            QMessageBox.warning(self, "Редагувати", "Виберіть рядок для редагування")
            return

        cars = db_manager.fetch_all_cars()
        self.current_car_id = cars[self.selected_row][0]
        car_record = cars[self.selected_row]

        # Формуємо словник для CarDialog
        self.dialog = CarDialog(self, data={
            "model": car_record[1],
            "year": car_record[2],
            "plate": car_record[3],
            "insurance_value": car_record[4],
            "owner_name": car_record[5],
            "owner_passport": car_record[6]
        })
        if self.dialog.exec_():
            new_data = self.dialog.get_data()
            try:
                db_manager.update_car(self.current_car_id, new_data)
                self.load_data()
            except Exception as e:
                QMessageBox.warning(self, "Помилка редагування", str(e))

    def delete_record(self):
        self.selected_row = self.table.currentRow()
        if self.selected_row < 0:
            QMessageBox.warning(self, "Видалити", "Виберіть рядок для видалення")
            return

        cars = db_manager.fetch_all_cars()
        if not cars or self.selected_row >= len(cars):
            QMessageBox.warning(self, "Помилка", "Обраний запис більше не існує.")
            self.load_data()
            return

        self.current_car_id = cars[self.selected_row][0]

        reply = QMessageBox.question(
            self, "Видалити",
            "Ви впевнені, що хочете видалити цю машину і всі її штрафи?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            try:
                # 🔹 1. Спочатку видаляємо всі факти, пов’язані з цією машиною
                db_manager.delete_facts_by_car_id(self.current_car_id)

                # 🔹 2. Потім видаляємо саму машину
                db_manager.delete_car(self.current_car_id)

                self.load_data()
            except Exception as e:
                QMessageBox.warning(self, "Помилка видалення", str(e))


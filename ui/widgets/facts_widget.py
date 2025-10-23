from PyQt5.QtWidgets import QMessageBox
from ui.widgets.base_table import BaseTableWidget
from database import db_manager
from ui.dialogs.facts_dialog import FactsDialog


class FactsWidget(BaseTableWidget):
    def __init__(self, parent=None):
        columns = [
            "Дата порушення", "Автомобіль", "Водій",
            "Вид порушення", "Розмір штрафу"
        ]
        super().__init__("Факти порушень", columns, db_manager.fetch_all_facts, parent)

        self.dialog = None
        self.selected_row = -1
        self.current_fact_id = None

    def add_record(self):
        cars = db_manager.fetch_all_cars()
        violations = db_manager.fetch_all_violations()

        self.dialog = FactsDialog(
            self,
            cars=[{"plate": c[3]} for c in cars],
            violations=[{"name": v[1], "fine": v[2]} for v in violations]
        )

        if self.dialog.exec_():
            selected_car_index = self.dialog._car_field.currentIndex()
            selected_violation_index = self.dialog._violation_field.currentIndex()

            fact_data = {
                "car_id": cars[selected_car_index][0],
                "violation_id": violations[selected_violation_index][0],
                "fine": self.dialog.fine,
                "owner_name": self.dialog.owner_name,
                "violation_date": self.dialog.date
            }

            try:
                db_manager.add_fact(fact_data)
                self.load_data()
            except Exception as e:
                QMessageBox.warning(self, "Помилка додавання", str(e))

    def edit_record(self):
        self.selected_row = self.table.currentRow()
        if self.selected_row < 0:
            QMessageBox.warning(self, "Редагувати", "Виберіть рядок для редагування")
            return

        facts = db_manager.fetch_all_facts()
        cars = db_manager.fetch_all_cars()
        violations = db_manager.fetch_all_violations()

        fact_record = facts[self.selected_row]
        self.current_fact_id = fact_record[0]

        current_car = next((c for c in cars if c[3] == fact_record[2]), None)
        current_violation = next((v for v in violations if v[1] == fact_record[4]), None)

        self.dialog = FactsDialog(
            self,
            data={
                "car": current_car[3] if current_car else "",
                "violation": current_violation[1] if current_violation else "",
                "date": fact_record[1],
                "owner_name": fact_record[3]
            },
            cars=[{"plate": c[3]} for c in cars],
            violations=[{"name": v[1], "fine": v[2]} for v in violations]
        )

        if self.dialog.exec_():
            selected_car_index = self.dialog._car_field.currentIndex()
            selected_violation_index = self.dialog._violation_field.currentIndex()

            new_fact_data = {
                "car_id": cars[selected_car_index][0],
                "violation_id": violations[selected_violation_index][0],
                "fine": self.dialog.fine,
                "owner_name": self.dialog.owner_name,
                "violation_date": self.dialog.date
            }

            try:
                db_manager.update_fact(self.current_fact_id, new_fact_data)
                self.load_data()
            except Exception as e:
                QMessageBox.warning(self, "Помилка редагування", str(e))

    def delete_record(self):
        self.selected_row = self.table.currentRow()
        if self.selected_row < 0:
            QMessageBox.warning(self, "Видалити", "Виберіть рядок для видалення")
            return

        facts = db_manager.fetch_all_facts()
        if self.selected_row >= len(facts):
            QMessageBox.warning(self, "Видалити", "Цей запис уже не існує в базі даних (можливо, пов'язане авто було видалено).")
            self.load_data()  # 🔄 оновити таблицю, щоб прибрати неактуальні рядки
            return

        self.current_fact_id = facts[self.selected_row][0]

        reply = QMessageBox.question(
            self, "Видалити",
            "Ви впевнені, що хочете видалити цей запис?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            try:
                db_manager.delete_fact(self.current_fact_id)
                self.load_data()
            except Exception as e:
                QMessageBox.warning(self, "Помилка видалення", str(e))


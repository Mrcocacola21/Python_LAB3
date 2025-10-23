from PyQt5.QtWidgets import QMessageBox
from ui.widgets.base_table import BaseTableWidget
from database import db_manager
from ui.dialogs.violation_dialog import ViolationDialog

class ViolationWidget(BaseTableWidget):
    def __init__(self, parent=None):
        columns = ["Вид порушення", "Розмір штрафу"]
        super().__init__("Види порушень", columns, db_manager.fetch_all_violations, parent)

        self.dialog = None
        self.selected_row = -1
        self.current_violation_id = None

    def add_record(self):
        self.dialog = ViolationDialog(self)
        if self.dialog.exec_():
            violation_data = self.dialog.get_data()
            try:
                db_manager.add_violation(violation_data)
                self.load_data()
            except Exception as e:
                QMessageBox.warning(self, "Помилка додавання", str(e))

    def edit_record(self):
        self.selected_row = self.table.currentRow()
        if self.selected_row < 0:
            QMessageBox.warning(self, "Редагувати", "Виберіть рядок для редагування")
            return

        violations = db_manager.fetch_all_violations()
        self.current_violation_id = violations[self.selected_row][0]
        violation_record = violations[self.selected_row]

        # Створюємо словник для передачі в діалог
        self.dialog = ViolationDialog(self, data={
            "violation_type": violation_record[1],
            "fine": violation_record[2]
        })
        if self.dialog.exec_():
            new_data = self.dialog.get_data()
            try:
                db_manager.update_violation(self.current_violation_id, new_data)
                self.load_data()
            except Exception as e:
                QMessageBox.warning(self, "Помилка редагування", str(e))

    def delete_record(self):
        self.selected_row = self.table.currentRow()
        if self.selected_row < 0:
            QMessageBox.warning(self, "Видалити", "Виберіть рядок для видалення")
            return

        violations = db_manager.fetch_all_violations()
        self.current_violation_id = violations[self.selected_row][0]

        reply = QMessageBox.question(
            self, "Видалити",
            "Ви впевнені, що хочете видалити цей запис?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            try:
                db_manager.delete_violation(self.current_violation_id)
                self.load_data()
            except Exception as e:
                QMessageBox.warning(self, "Помилка видалення", str(e))

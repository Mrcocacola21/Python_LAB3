import sys
import os
from PyQt5.QtWidgets import QApplication, QMessageBox
from database.db_init import init_db
from ui.main_window import MainWindow

def main():
    # ==============================
    # 1. Ініціалізація БД
    # ==============================
    try:
        init_db()  # Створює таблиці, якщо їх ще нема
    except Exception as e:
        QMessageBox.critical(None, "Помилка бази даних", f"Не вдалося ініціалізувати БД:\n{e}")
        sys.exit(1)

    # ==============================
    # 2. Ініціалізація QApplication
    # ==============================
    app = QApplication(sys.argv)

    # ==============================
    # 3. Підключення стилів
    # ==============================
    style_path = os.path.join("resources", "styles.qss")
    if os.path.exists(style_path):
        with open(style_path, "r", encoding="utf-8") as f:
            app.setStyleSheet(f.read())
    else:
        print("⚠️ styles.qss не знайдено, буде використано дефолтні стилі.")

    # ==============================
    # 4. Створення головного вікна
    # ==============================
    window = MainWindow()
    window.show()

    # ==============================
    # 5. Запуск головного циклу програми
    # ==============================
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

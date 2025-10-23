from PyQt5.QtWidgets import QMainWindow, QTabWidget, QAction, QMessageBox
from ui.widgets.car_widget import CarWidget
from ui.widgets.violation_widget import ViolationWidget
from ui.widgets.facts_widget import FactsWidget
from export import export_docx, export_excel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Заголовок і розмір вікна
        self.setWindowTitle("Облік порушень ПДР")
        self.resize(1000, 600)

        # --------------------------
        # Таби для всіх таблиць
        # --------------------------
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.car_tab = CarWidget()
        self.violation_tab = ViolationWidget()
        self.facts_tab = FactsWidget()

        self.tabs.addTab(self.car_tab, "Автомобілі")
        self.tabs.addTab(self.violation_tab, "Види порушень")
        self.tabs.addTab(self.facts_tab, "Факти порушень")

        # --------------------------
        # Меню
        # --------------------------
        self.menu = self.menuBar()

        # Файл
        file_menu = self.menu.addMenu("Файл")

        # Експорт у DOCX
        export_docx_action = QAction("Експорт у DOCX", self)
        export_docx_action.triggered.connect(self.export_docx)
        file_menu.addAction(export_docx_action)

        # Експорт у XLSX
        export_excel_action = QAction("Експорт у XLSX", self)
        export_excel_action.triggered.connect(self.export_excel)
        file_menu.addAction(export_excel_action)

        file_menu.addSeparator()

        # Вихід
        exit_action = QAction("Вихід", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

    # --------------------------
    # Методи експорту
    # --------------------------
    def export_docx(self):
        try:
            export_docx.export_to_docx("traffic.db")
            QMessageBox.information(self, "Експорт", "Успішно експортовано у DOCX!")
        except Exception as e:
            QMessageBox.warning(self, "Помилка експорту", str(e))

    def export_excel(self):
        try:
            export_excel.export_to_excel("traffic.db")
            QMessageBox.information(self, "Експорт", "Успішно експортовано у XLSX!")
        except Exception as e:
            QMessageBox.warning(self, "Помилка експорту", str(e))

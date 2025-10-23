from docx import Document
from docx.shared import Inches
import sqlite3
import os

def export_to_docx(db_path: str, output_path: str = "traffic_export.docx"):
    """
    Експортує всі таблиці з бази даних у DOCX-файл.
    """
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"База даних '{db_path}' не знайдена.")

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    document = Document()
    document.add_heading("Звіт: Облік порушень ПДР", 0)

    # Отримуємо всі таблиці
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    for (table_name,) in tables:
        document.add_heading(f"Таблиця: {table_name}", level=1)
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = [col[1] for col in cursor.fetchall()]

        cursor.execute(f"SELECT * FROM {table_name}")
        rows = cursor.fetchall()

        # Створюємо таблицю у DOCX
        table = document.add_table(rows=1, cols=len(columns))
        hdr_cells = table.rows[0].cells
        for i, col_name in enumerate(columns):
            hdr_cells[i].text = col_name

        for row in rows:
            row_cells = table.add_row().cells
            for i, value in enumerate(row):
                row_cells[i].text = str(value)

        document.add_paragraph()

    conn.close()
    document.save(output_path)
    print(f"✅ Експорт завершено: {output_path}")

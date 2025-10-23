import pandas as pd
import sqlite3
import os

def export_to_excel(db_path: str, output_path: str = "traffic_export.xlsx"):
    """
    Експортує всі таблиці з бази даних у один Excel-файл (окремі листи).
    """
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"База даних '{db_path}' не знайдена.")

    conn = sqlite3.connect(db_path)
    writer = pd.ExcelWriter(output_path, engine="openpyxl")

    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    for (table_name,) in tables:
        df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
        df.to_excel(writer, sheet_name=table_name[:31], index=False)

    writer.close()
    conn.close()
    print(f"✅ Експорт завершено: {output_path}")

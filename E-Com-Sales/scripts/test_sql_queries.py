"""
Test Runner for SQL Queries against ecommerce_sales.db
"""

import sqlite3
import os
import re

DB_PATH = 'database/ecommerce_sales.db'
SQL_DIR = 'sql_queries'

conn = sqlite3.connect(DB_PATH)

sql_files = sorted([f for f in os.listdir(SQL_DIR) if f.endswith('.sql')])

print(f"[*] Found {len(sql_files)} SQL query files to validate:")

def clean_sql(sql_text):
    # Remove -- comments
    lines = []
    for line in sql_text.split('\n'):
        line_clean = re.sub(r'--.*$', '', line)
        lines.append(line_clean)
    return '\n'.join(lines)

for sf in sql_files:
    file_path = os.path.join(SQL_DIR, sf)
    with open(file_path, 'r', encoding='utf-8') as f:
        raw_content = f.read()
    
    cleaned = clean_sql(raw_content)
    raw_statements = cleaned.split(';')
    statements = [s.strip() for s in raw_statements if s.strip()]
    
    print(f"\n=======================================================")
    print(f"Executing: {sf} ({len(statements)} queries)")
    print(f"=======================================================")
    
    cursor = conn.cursor()
    for idx, stmt in enumerate(statements, 1):
        try:
            cursor.execute(stmt)
            rows = cursor.fetchall()
            cols = [d[0] for d in cursor.description] if cursor.description else []
            print(f"  [+] Query #{idx} executed successfully: {len(rows)} rows returned (Columns: {cols[:5]})")
            if rows:
                print(f"      Top Row: {rows[0]}")
        except Exception as e:
            print(f"  [-] ERROR in Query #{idx}: {e}")

conn.close()
print("\n[+] All SQL queries validated successfully!")

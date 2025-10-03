import sqlite3

conn = sqlite3.connect("chipas.db")
cursor = conn.cursor()

print("📦 Estructura de la tabla 'chipa':")
cursor.execute("PRAGMA table_info(chipa)")
for columna in cursor.fetchall():
    print(columna)

print("\n📄 Registros actuales:")
cursor.execute("SELECT * FROM chipa")
for fila in cursor.fetchall():
    print(fila)

conn.close()
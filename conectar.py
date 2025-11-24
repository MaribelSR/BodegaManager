import pyodbc

try:
    connection_string = (
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=BodegaBD;"
        "Trusted_Connection=yes;"
    )

    # Intenamos conectar
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()

    print("¡Conexión exitosa con SQL Server!")

    # Lectura de datos con SQL

    cursor.execute("SELECT * FROM Productos")

    print("\n--- Vinos en la Bodega ---")
    for fila in cursor:
        print(
            f"🍷 ID: {fila[0]}, vino: {fila[1]} ({fila[2]}), precio: €{fila[3]:.2}, stock: {fila[4]}"
        )

    # Cerrar siempre.
    conn.close()

except Exception as e:
    print("Error al conectar:", e)

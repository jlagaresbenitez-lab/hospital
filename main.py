from models.database import DatabaseConnection
from views.entidad_view import EntidadView


def main():
    print("=" * 40)
    print(" SISTEMA DE GESTION HOSPITALARIA")
    print("=" * 40)

    db = DatabaseConnection()
    conn = None

    try:
        conn = db.conectar()
        print("Conexion con MySQL exitosa.")
    except Exception as error:
        print("No se pudo conectar a MySQL.")
        print("Detalle:", error)
        input("\nPresiona ENTER para salir...")
        return
    finally:
        if conn is not None and conn.is_connected():
            conn.close()

    vista = EntidadView()
    vista.mostrar_menu()

    input("\nPresiona ENTER para salir...")


if __name__ == "__main__":
    main()
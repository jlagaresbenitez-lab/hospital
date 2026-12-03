class MedicoView:
    """Vista de consola para el módulo Médicos (7 acciones)."""

    def menu(self) -> str:
        print("\n--- MÉDICOS ---")
        print("1. Listar")
        print("2. Obtener por ID")
        print("3. Buscar")
        print("4. Insertar")
        print("5. Actualizar")
        print("6. Eliminar")
        print("7. Contar")
        print("0. Volver")
        return input("Opción: ").strip()

    def msg(self, texto: str):
        print(f"=> {texto}")

    def mostrar_filas(self, filas: list[dict] | None):
        if not filas:
            print("Sin registros.")
            return
        for fila in filas:
            print(fila)

    def pedir_id(self) -> str:
        return input("ID médico: ").strip()

    def pedir_texto(self) -> str:
        return input("Texto a buscar: ").strip()

    def pedir_datos(self, con_id: bool = False) -> dict:
        datos: dict[str, str] = {}
        if con_id:
            datos["id_val"] = input("ID médico a actualizar: ").strip()
        datos["nombre"] = input("Nombre del médico: ").strip()
        datos["especialidad"] = input("Especialidad: ").strip()
        datos["registro_medico"] = input("Registro médico: ").strip()
        datos["telefono"] = input("Teléfono: ").strip()
        estado = input("Estado (Activo por defecto): ").strip()
        datos["estado"] = estado if estado else "Activo"
        return datos
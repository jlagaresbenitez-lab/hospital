class OrdenView:
    """Vista de consola para el módulo Órdenes (7 acciones)."""

    def menu(self) -> str:
        print("\n--- ÓRDENES ---")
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
        return input("ID orden: ").strip()

    def pedir_texto(self) -> str:
        return input("Texto a buscar: ").strip()

    def pedir_datos(self, con_id: bool = False) -> dict:
        datos: dict[str, str] = {}
        if con_id:
            datos["id_val"] = input("ID orden a actualizar: ").strip()
        datos["id_paciente"] = input("ID paciente: ").strip()
        datos["id_medico"] = input("ID médico: ").strip()
        tipo_orden = input("Tipo de orden (Médica por defecto): ").strip()
        datos["tipo_orden"] = tipo_orden if tipo_orden else "Médica"
        estado = input("Estado (Pendiente por defecto): ").strip()
        datos["estado"] = estado if estado else "Pendiente"
        datos["observacion"] = input("Observación: ").strip()
        return datos
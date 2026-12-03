class DetalleOrdenView:
    """Vista de consola para el módulo Detalle de Órdenes (7 acciones)."""

    def menu(self) -> str:
        print("\n--- DETALLE DE ÓRDENES ---")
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
        return input("ID detalle: ").strip()

    def pedir_texto(self) -> str:
        return input("Texto a buscar: ").strip()

    def pedir_datos(self, con_id: bool = False) -> dict:
        datos: dict[str, str] = {}
        if con_id:
            datos["id_val"] = input("ID detalle a actualizar: ").strip()
        datos["id_orden"] = input("ID orden: ").strip()
        datos["id_servicio"] = input("ID servicio: ").strip()
        cantidad = input("Cantidad (1 por defecto): ").strip()
        datos["cantidad"] = cantidad if cantidad else "1"
        datos["observacion"] = input("Observación: ").strip()
        return datos
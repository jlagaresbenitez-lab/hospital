class MedicamentoView:
    """Vista de consola para el módulo Medicamentos (7 acciones)."""

    def menu(self) -> str:
        print("\n--- MEDICAMENTOS ---")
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
        return input("ID medicamento: ").strip()

    def pedir_texto(self) -> str:
        return input("Texto a buscar: ").strip()

    def pedir_datos(self, con_id: bool = False) -> dict:
        datos: dict[str, str] = {}
        if con_id:
            datos["id_val"] = input("ID medicamento a actualizar: ").strip()
        datos["nombre"] = input("Nombre medicamento: ").strip()
        datos["presentacion"] = input("Presentación: ").strip()
        stock = input("Stock (0 por defecto): ").strip()
        datos["stock"] = stock if stock else "0"
        precio = input("Precio unitario (0.0 por defecto): ").strip()
        datos["precio_unitario"] = precio if precio else "0.0"
        return datos
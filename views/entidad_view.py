from controllers.entidad_controller import EntidadController


class EntidadView:
    def __init__(self, controller: EntidadController | None = None):
        self.controller = controller or EntidadController()

    def mostrar_menu(self):
        while True:
            print("\n--- GESTION DE ENTIDADES ---")
            print("1. Listar")
            print("2. Buscar por ID")
            print("3. Guardar")
            print("4. Actualizar")
            print("5. Eliminar")
            print("0. Volver")

            opcion = input("Elige una opcion: ").strip()

            if opcion == "1":
                self.listar()
            elif opcion == "2":
                self.buscar()
            elif opcion == "3":
                self.guardar()
            elif opcion == "4":
                self.actualizar()
            elif opcion == "5":
                self.eliminar()
            elif opcion == "0":
                break
            else:
                print("Opcion no valida.")

    def _pedir_activo(self) -> bool:
        resp = input("Activo? (s/n, enter = s): ").strip().lower()
        return resp in ("", "s", "si", "sí", "1", "true")

    def listar(self):
        ok, datos = self.controller.listar_entidades()
        if not ok:
            print("Error:", datos)
            return

        if not datos:
            print("No hay registros.")
            return

        for fila in datos:
            id_val = fila.get("id_item", fila.get("id", ""))
            nombre = fila.get("nombre", "")
            activo = fila.get("activo", True)
            print(f"ID: {id_val} | Nombre: {nombre} | Activo: {activo}")

    def buscar(self):
        id_item = input("ID a buscar: ").strip()
        ok, datos = self.controller.buscar_entidad(id_item)
        if not ok:
            print("Error:", datos)
            return
        print(datos)

    def guardar(self):
        nombre = input("Nombre: ").strip()
        activo = self._pedir_activo()
        ok, resultado = self.controller.crear_entidad(nombre, activo)
        print("Registro guardado." if ok else f"Error: {resultado}")

    def actualizar(self):
        id_item = input("ID a actualizar: ").strip()
        nombre = input("Nuevo nombre: ").strip()
        activo = self._pedir_activo()
        ok, resultado = self.controller.actualizar_entidad(id_item, nombre, activo)
        print("Registro actualizado." if ok else f"Error: {resultado}")

    def eliminar(self):
        id_item = input("ID a eliminar: ").strip()
        ok, resultado = self.controller.eliminar_entidad(id_item)
        print("Registro eliminado." if ok else f"Error: {resultado}")
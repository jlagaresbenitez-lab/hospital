from controllers.cita_controller import CitaController


class CitaView:
    def __init__(self, controller: CitaController | None = None):
        self.controller = controller or CitaController()

    @staticmethod
    def _mostrar_resultado(resultado) -> bool:
        if isinstance(resultado, tuple) and len(resultado) >= 3:
            ok, datos, mensaje = resultado[0], resultado[1], resultado[2]
            estado = "OK" if ok else "ERROR"
            print(f"[{estado}] {mensaje}")
            if datos:
                for fila in datos:
                    print("  -", fila)
            return bool(ok)
        print(resultado)
        return True

    def listar(self) -> bool:
        return self._mostrar_resultado(self.controller.listar())

    def obtener(self, id_val: int) -> bool:
        return self._mostrar_resultado(self.controller.obtener(id_val))

    def buscar(self, texto: str) -> bool:
        return self._mostrar_resultado(self.controller.buscar(texto))

    def insertar(
        self,
        id_paciente: int,
        id_medico: int,
        id_consultorio: int,
        motivo: str = "",
        **extra,
    ) -> bool:
        return self._mostrar_resultado(
            self.controller.insertar(id_paciente, id_medico, id_consultorio, motivo, **extra)
        )

    def actualizar(
        self,
        id_val: int,
        id_paciente: int,
        id_medico: int,
        id_consultorio: int,
        motivo: str = "",
        **extra,
    ) -> bool:
        return self._mostrar_resultado(
            self.controller.actualizar(
                id_val, id_paciente, id_medico, id_consultorio, motivo, **extra
            )
        )

    def eliminar(self, id_val: int) -> bool:
        return self._mostrar_resultado(self.controller.eliminar(id_val))

    def contar(self) -> bool:
        return self._mostrar_resultado(self.controller.contar())

    def menu(self):
        while True:
            print("\n--- MÓDULO CITAS ---")
            print("1. Listar")
            print("2. Buscar")
            print("3. Insertar")
            print("4. Actualizar")
            print("5. Eliminar")
            print("6. Contar")
            print("0. Volver")
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "0":
                break
            elif opcion == "1":
                self.listar()
            elif opcion == "2":
                texto = input("Texto a buscar: ").strip()
                self.buscar(texto)
            elif opcion == "3":
                try:
                    id_pac = int(input("ID Paciente: ").strip())
                    id_med = int(input("ID Médico: ").strip())
                    id_con = int(input("ID Consultorio: ").strip())
                    motivo = input("Motivo: ").strip()
                    self.insertar(id_pac, id_med, id_con, motivo)
                except ValueError:
                    print("[ERROR] Los IDs deben ser números enteros.")
            elif opcion == "4":
                try:
                    id_cita = int(input("ID Cita a actualizar: ").strip())
                    id_pac = int(input("ID Paciente: ").strip())
                    id_med = int(input("ID Médico: ").strip())
                    id_con = int(input("ID Consultorio: ").strip())
                    motivo = input("Motivo: ").strip()
                    self.actualizar(id_cita, id_pac, id_med, id_con, motivo)
                except ValueError:
                    print("[ERROR] Los IDs deben ser números enteros.")
            elif opcion == "5":
                try:
                    id_cita = int(input("ID Cita a eliminar: ").strip())
                    self.eliminar(id_cita)
                except ValueError:
                    print("[ERROR] El ID debe ser un número entero.")
            elif opcion == "6":
                self.contar()
            else:
                print("[ERROR] Opción no válida.")
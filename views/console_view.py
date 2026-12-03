
class ConsoleView:

    def menu_modulos(self):
        print("\n" + "=" * 45)
        print("       SISTEMA DE GESTIÓN HOSPITALARIA")
        print("=" * 45)
        print("1. Gestión de pacientes")
        print("2. Gestión de médicos")
        print("3. Gestión de consultorios")
        print("4. Gestión de medicamentos")
        print("5. Gestión de citas")
        print("6. Gestión de órdenes")
        print("7. Gestión de detalles de órdenes")
        print("0. Salir")
        print("=" * 45)

        return input("Seleccione una opción: ").strip()

    def msg(self, mensaje):
        print(f"\n{mensaje}")

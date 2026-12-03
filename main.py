
from controllers.cita_controller import CitaController
from controllers.consultorio_controller import ConsultorioController
from controllers.detalle_orden_controller import DetalleOrdenController
from controllers.medicamento_controller import MedicamentoController
from controllers.medico_controller import MedicoController
from controllers.orden_controller import OrdenController
from controllers.paciente_controller import PacienteController

from views.cita_view import CitaView
from views.console_view import ConsoleView
from views.consultorio_view import ConsultorioView
from views.detalle_orden_view import DetalleOrdenView
from views.medicamento_view import MedicamentoView
from views.medico_view import MedicoView
from views.orden_view import OrdenView


# VISTA DE PACIENTES INCLUIDA EN ESTE ARCHIVO
class PacienteView:

    def menu(self):
        print("\n--- GESTIÓN DE PACIENTES ---")
        print("1. Listar")
        print("2. Obtener por ID")
        print("3. Buscar")
        print("4. Insertar")
        print("5. Actualizar")
        print("6. Eliminar")
        print("7. Contar")
        print("0. Volver")
        return input("Opción: ").strip()

    def msg(self, texto):
        print(f"=> {texto}")

    def mostrar_filas(self, filas):
        if not filas:
            print("Sin registros.")
            return

        for fila in filas:
            print(fila)

    def pedir_id(self):
        return input("ID paciente: ").strip()

    def pedir_texto(self):
        return input("Texto a buscar: ").strip()

    def pedir_datos(self, con_id=False):
        datos = {}

        if con_id:
            datos["id_val"] = input("ID paciente: ").strip()

        datos["nombre"] = input("Nombre: ").strip()
        datos["documento"] = input("Documento: ").strip()
        datos["telefono"] = input("Teléfono: ").strip()
        datos["correo"] = input("Correo: ").strip()
        datos["estado"] = (
            input("Estado (Activo/Inactivo): ").strip() or "Activo"
        )

        return datos


def ejecutar_modulo_vista(vista, ejecutar_accion):
    while True:
        op = vista.menu()

        if op == "0":
            break

        if op not in {"1", "2", "3", "4", "5", "6", "7"}:
            vista.msg("Opción no válida.")
            continue

        ejecutar_accion(op)


def _leer_entero(vista, valor, mensaje_error="El valor debe ser un número entero."):
    try:
        return int(valor)
    except (ValueError, TypeError):
        vista.msg(mensaje_error)
        return None


def _leer_float(vista, valor, mensaje_error="El valor debe ser numérico."):
    try:
        return float(valor)
    except (ValueError, TypeError):
        vista.msg(mensaje_error)
        return None


def gestionar_pacientes(ctrl, vista):
    def accion(op):
        if op == "1":
            ok, filas, msg = ctrl.listar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "2":
            id_val = _leer_entero(
                vista, vista.pedir_id(), "El ID debe ser un número entero."
            )
            if id_val is None:
                return

            ok, filas, msg = ctrl.obtener(id_val)
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "3":
            ok, filas, msg = ctrl.buscar(vista.pedir_texto())
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "4":
            d = vista.pedir_datos()
            ok, filas, msg = ctrl.insertar(
                d.get("nombre", ""),
                d.get("documento", ""),
                d.get("telefono", ""),
                d.get("correo", ""),
                d.get("estado", "Activo"),
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "5":
            d = vista.pedir_datos(con_id=True)
            id_val = _leer_entero(
                vista, d.get("id_val", ""), "El ID debe ser un número entero."
            )
            if id_val is None:
                return

            ok, filas, msg = ctrl.actualizar(
                id_val,
                d.get("nombre", ""),
                d.get("documento", ""),
                d.get("telefono", ""),
                d.get("correo", ""),
                d.get("estado", "Activo"),
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "6":
            id_val = _leer_entero(
                vista, vista.pedir_id(), "El ID debe ser un número entero."
            )
            if id_val is None:
                return

            ok, _, msg = ctrl.eliminar(id_val)
            vista.msg(msg)

        elif op == "7":
            ok, filas, msg = ctrl.contar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

    ejecutar_modulo_vista(vista, accion)


def gestionar_medicos(ctrl, vista):
    def accion(op):
        if op == "1":
            ok, filas, msg = ctrl.listar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "2":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, filas, msg = ctrl.obtener(id_val)
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "3":
            ok, filas, msg = ctrl.buscar(vista.pedir_texto())
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "4":
            d = vista.pedir_datos(con_id=False)
            ok, filas, msg = ctrl.insertar(
                d.get("nombre", ""),
                d.get("especialidad", ""),
                d.get("registro_medico", ""),
                d.get("telefono", ""),
                d.get("estado", "Activo"),
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "5":
            d = vista.pedir_datos(con_id=True)
            id_val = _leer_entero(vista, d.get("id_val", ""))
            if id_val is None:
                return

            ok, filas, msg = ctrl.actualizar(
                id_val,
                d.get("nombre", ""),
                d.get("especialidad", ""),
                d.get("registro_medico", ""),
                d.get("telefono", ""),
                d.get("estado", "Activo"),
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "6":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, _, msg = ctrl.eliminar(id_val)
            vista.msg(msg)

        elif op == "7":
            ok, filas, msg = ctrl.contar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

    ejecutar_modulo_vista(vista, accion)


def gestionar_consultorios(ctrl, vista):
    def accion(op):
        if op == "1":
            ok, filas, msg = ctrl.listar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "2":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, filas, msg = ctrl.obtener(id_val)
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "3":
            ok, filas, msg = ctrl.buscar(vista.pedir_texto())
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "4":
            d = vista.pedir_datos(con_id=False)
            piso = _leer_entero(vista, d.get("piso", ""), "El piso debe ser entero.")
            if piso is None:
                return

            ok, filas, msg = ctrl.insertar(
                d.get("numero", ""),
                piso,
                d.get("especialidad", ""),
                d.get("estado", "Disponible"),
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "5":
            d = vista.pedir_datos(con_id=True)
            id_val = _leer_entero(vista, d.get("id_val", ""))
            piso = _leer_entero(vista, d.get("piso", ""))

            if id_val is None or piso is None:
                return

            ok, filas, msg = ctrl.actualizar(
                id_val,
                d.get("numero", ""),
                piso,
                d.get("especialidad", ""),
                d.get("estado", "Disponible"),
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "6":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, _, msg = ctrl.eliminar(id_val)
            vista.msg(msg)

        elif op == "7":
            ok, filas, msg = ctrl.contar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

    ejecutar_modulo_vista(vista, accion)


def gestionar_medicamentos(ctrl, vista):
    def accion(op):
        if op == "1":
            ok, filas, msg = ctrl.listar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "2":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, filas, msg = ctrl.obtener(id_val)
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "3":
            ok, filas, msg = ctrl.buscar(vista.pedir_texto())
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "4":
            d = vista.pedir_datos(con_id=False)
            stock = _leer_entero(vista, d.get("stock", "0"))
            precio = _leer_float(vista, d.get("precio_unitario", "0.0"))

            if stock is None or precio is None:
                return

            ok, filas, msg = ctrl.insertar(
                d.get("nombre", ""),
                d.get("presentacion", ""),
                stock,
                precio,
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "5":
            d = vista.pedir_datos(con_id=True)
            id_val = _leer_entero(vista, d.get("id_val", ""))
            stock = _leer_entero(vista, d.get("stock", "0"))
            precio = _leer_float(vista, d.get("precio_unitario", "0.0"))

            if id_val is None or stock is None or precio is None:
                return

            ok, filas, msg = ctrl.actualizar(
                id_val,
                d.get("nombre", ""),
                d.get("presentacion", ""),
                stock,
                precio,
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "6":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, _, msg = ctrl.eliminar(id_val)
            vista.msg(msg)

        elif op == "7":
            ok, filas, msg = ctrl.contar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

    ejecutar_modulo_vista(vista, accion)


def gestionar_citas(ctrl, vista):
    def accion(op):
        if op == "1":
            ok, filas, msg = ctrl.listar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "2":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, filas, msg = ctrl.obtener(id_val)
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "3":
            ok, filas, msg = ctrl.buscar(vista.pedir_texto())
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "4":
            d = vista.pedir_datos(con_id=False)
            id_pac = _leer_entero(vista, d.get("id_paciente", ""))
            id_med = _leer_entero(vista, d.get("id_medico", ""))
            id_con = _leer_entero(vista, d.get("id_consultorio", ""))

            if id_pac is None or id_med is None or id_con is None:
                return

            ok, filas, msg = ctrl.insertar(
                id_pac, id_med, id_con, d.get("motivo", "")
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "5":
            d = vista.pedir_datos(con_id=True)
            id_val = _leer_entero(vista, d.get("id_val", ""))
            id_pac = _leer_entero(vista, d.get("id_paciente", ""))
            id_med = _leer_entero(vista, d.get("id_medico", ""))
            id_con = _leer_entero(vista, d.get("id_consultorio", ""))

            if id_val is None or id_pac is None or id_med is None or id_con is None:
                return

            ok, filas, msg = ctrl.actualizar(
                id_val, id_pac, id_med, id_con, d.get("motivo", "")
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "6":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, _, msg = ctrl.eliminar(id_val)
            vista.msg(msg)

        elif op == "7":
            ok, filas, msg = ctrl.contar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

    ejecutar_modulo_vista(vista, accion)


def gestionar_ordenes(ctrl, vista):
    def accion(op):
        if op == "1":
            ok, filas, msg = ctrl.listar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "2":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, filas, msg = ctrl.obtener(id_val)
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "3":
            ok, filas, msg = ctrl.buscar(vista.pedir_texto())
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "4":
            d = vista.pedir_datos(con_id=False)
            id_pac = _leer_entero(vista, d.get("id_paciente", ""))
            id_med = _leer_entero(vista, d.get("id_medico", ""))

            if id_pac is None or id_med is None:
                return

            ok, filas, msg = ctrl.insertar(
                id_pac,
                id_med,
                d.get("tipo_orden", "Médica"),
                d.get("estado", "Pendiente"),
                d.get("observacion", ""),
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "5":
            d = vista.pedir_datos(con_id=True)
            id_val = _leer_entero(vista, d.get("id_val", ""))
            id_pac = _leer_entero(vista, d.get("id_paciente", ""))
            id_med = _leer_entero(vista, d.get("id_medico", ""))

            if id_val is None or id_pac is None or id_med is None:
                return

            ok, filas, msg = ctrl.actualizar(
                id_val,
                id_pac,
                id_med,
                d.get("tipo_orden", "Médica"),
                d.get("estado", "Pendiente"),
                d.get("observacion", ""),
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "6":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, _, msg = ctrl.eliminar(id_val)
            vista.msg(msg)

        elif op == "7":
            ok, filas, msg = ctrl.contar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

    ejecutar_modulo_vista(vista, accion)


def gestionar_detalle_ordenes(ctrl, vista):
    def accion(op):
        if op == "1":
            ok, filas, msg = ctrl.listar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "2":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, filas, msg = ctrl.obtener(id_val)
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "3":
            ok, filas, msg = ctrl.buscar(vista.pedir_texto())
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "4":
            d = vista.pedir_datos(con_id=False)
            id_ord = _leer_entero(vista, d.get("id_orden", ""))
            id_srv = _leer_entero(vista, d.get("id_servicio", ""))
            cant = _leer_entero(vista, d.get("cantidad", "1"))

            if id_ord is None or id_srv is None or cant is None:
                return

            ok, filas, msg = ctrl.insertar(
                id_ord, id_srv, cant, d.get("observacion", "")
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "5":
            d = vista.pedir_datos(con_id=True)
            id_val = _leer_entero(vista, d.get("id_val", ""))
            id_ord = _leer_entero(vista, d.get("id_orden", ""))
            id_srv = _leer_entero(vista, d.get("id_servicio", ""))
            cant = _leer_entero(vista, d.get("cantidad", "1"))

            if id_val is None or id_ord is None or id_srv is None or cant is None:
                return

            ok, filas, msg = ctrl.actualizar(
                id_val, id_ord, id_srv, cant, d.get("observacion", "")
            )
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

        elif op == "6":
            id_val = _leer_entero(vista, vista.pedir_id())
            if id_val is None:
                return
            ok, _, msg = ctrl.eliminar(id_val)
            vista.msg(msg)

        elif op == "7":
            ok, filas, msg = ctrl.contar()
            vista.msg(msg)
            if ok:
                vista.mostrar_filas(filas)

    ejecutar_modulo_vista(vista, accion)


def main():
    menu_principal = ConsoleView()

    vistas = {
        "1": PacienteView(),
        "2": MedicoView(),
        "3": ConsultorioView(),
        "4": MedicamentoView(),
        "5": CitaView(),
        "6": OrdenView(),
        "7": DetalleOrdenView(),
    }

    controladores = {
        "1": PacienteController(),
        "2": MedicoController(),
        "3": ConsultorioController(),
        "4": MedicamentoController(),
        "5": CitaController(),
        "6": OrdenController(),
        "7": DetalleOrdenController(),
    }

    acciones = {
        "1": lambda: gestionar_pacientes(controladores["1"], vistas["1"]),
        "2": lambda: gestionar_medicos(controladores["2"], vistas["2"]),
        "3": lambda: gestionar_consultorios(controladores["3"], vistas["3"]),
        "4": lambda: gestionar_medicamentos(controladores["4"], vistas["4"]),
        "5": lambda: gestionar_citas(controladores["5"], vistas["5"]),
        "6": lambda: gestionar_ordenes(controladores["6"], vistas["6"]),
        "7": lambda: gestionar_detalle_ordenes(controladores["7"], vistas["7"]),
    }

    while True:
        opcion = menu_principal.menu_modulos()

        if opcion == "0":
            menu_principal.msg("Saliendo del sistema.")
            break

        if opcion in acciones:
            acciones[opcion]()
        else:
            menu_principal.msg("Módulo no válido.")


if __name__ == "__main__":
    main()

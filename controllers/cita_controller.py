
from models.modelos_7 import CitaModelo
from utils.exceptions import ErrorApp

try:
    from models.cita import Cita
except ImportError:
    Cita = None


def _construir_cita(
    id_paciente,
    id_medico,
    id_consultorio,
    motivo,
    id_cita=None
):
    if Cita is not None:
        if id_cita is None:
            return Cita(
                id_paciente,
                id_medico,
                id_consultorio,
                motivo
            )

        return Cita(
            id_paciente,
            id_medico,
            id_consultorio,
            motivo,
            id_cita=id_cita
        )

    data = {
        "id_paciente": id_paciente,
        "id_medico": id_medico,
        "id_consultorio": id_consultorio,
        "motivo": motivo
    }

    if id_cita is not None:
        data["id_cita"] = id_cita

    return data


class CitaController:
    """Controlador del módulo Citas."""

    def __init__(self):
        self.modelo = CitaModelo()

    def listar(self):
        try:
            return True, self.modelo.listar(), "Citas listadas."
        except ErrorApp as e:
            return False, [], str(e)

    def obtener(self, id_val):
        try:
            dato = self.modelo.obtener(id_val)
            return True, [dato] if dato else [], "Consulta por ID lista."
        except ErrorApp as e:
            return False, [], str(e)

    def buscar(self, texto):
        try:
            return True, self.modelo.buscar(texto), "Búsqueda lista."
        except ErrorApp as e:
            return False, [], str(e)

    def insertar(
        self,
        id_paciente,
        id_medico,
        id_consultorio,
        motivo
    ):
        try:
            entidad = _construir_cita(
                id_paciente,
                id_medico,
                id_consultorio,
                motivo
            )

            nuevo_id = self.modelo.insertar(entidad)

            payload = (
                entidad.to_dict()
                if hasattr(entidad, "to_dict")
                else entidad
            )

            return True, [payload], f"Cita creada con ID {nuevo_id}."

        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def actualizar(
        self,
        id_val,
        id_paciente,
        id_medico,
        id_consultorio,
        motivo
    ):
        try:
            entidad = _construir_cita(
                id_paciente,
                id_medico,
                id_consultorio,
                motivo,
                id_cita=id_val
            )

            self.modelo.actualizar(entidad)

            payload = (
                entidad.to_dict()
                if hasattr(entidad, "to_dict")
                else entidad
            )

            return True, [payload], f"Cita {id_val} actualizada."

        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def eliminar(self, id_val):
        try:
            self.modelo.eliminar(id_val)
            return True, [], f"Cita {id_val} eliminada."
        except ErrorApp as e:
            return False, [], str(e)

    def contar(self):
        try:
            total = self.modelo.contar()
            return True, [{"total_citas": total}], f"Total de citas: {total}"
        except ErrorApp as e:
            return False, [], str(e)

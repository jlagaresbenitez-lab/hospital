from models.entidades_7 import Medico
from models.modelos_7 import MedicoModelo
from utils.exceptions import ErrorApp


class MedicoController:
    """Controlador del módulo Médicos (7 operaciones)."""

    def __init__(self):
        self.modelo = MedicoModelo()

    def listar(self):
        try:
            return True, self.modelo.listar(), "Médicos listados."
        except ErrorApp as e:
            return False, [], str(e)

    def obtener(self, id_val: int):
        try:
            dato = self.modelo.obtener(id_val)
            return True, [dato] if dato else [], "Consulta por ID de médico lista."
        except ErrorApp as e:
            return False, [], str(e)

    def buscar(self, texto: str):
        try:
            return True, self.modelo.buscar(texto), "Búsqueda de médicos lista."
        except ErrorApp as e:
            return False, [], str(e)

    def insertar(self, doc: str, nom: str, correo: str, id_esp: int, tarifa: float):
        try:
            entidad = Medico(doc, nom, correo, id_esp, tarifa)
            nuevo_id = self.modelo.insertar(entidad)
            return True, [entidad.to_dict()], f"Médico creado con ID {nuevo_id}: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def actualizar(self, id_val: int, doc: str, nom: str, correo: str, id_esp: int, tarifa: float):
        try:
            entidad = Medico(doc, nom, correo, id_esp, tarifa, id_medico=id_val)
            self.modelo.actualizar(entidad)
            return True, [entidad.to_dict()], f"Médico {id_val} actualizado: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def eliminar(self, id_val: int):
        try:
            self.modelo.eliminar(id_val)
            return True, [], f"Médico {id_val} eliminado."
        except ErrorApp as e:
            return False, [], str(e)

    def contar(self):
        try:
            total = self.modelo.contar()
            return True, [{"total_medicos": total}], f"Total de médicos: {total}"
        except ErrorApp as e:
            return False, [], str(e)
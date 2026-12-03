class Medico:
    """Entidad Medico."""

    def __init__(
        self,
        nombre: str,
        especialidad: str,
        registro_medico: str = "",
        telefono: str = "",
        estado: str = "Activo",
        id_medico: int | None = None,
    ):
        self.id_medico = int(id_medico) if id_medico is not None else None
        nombre_limpio = str(nombre).strip()
        if not nombre_limpio:
            raise ValueError("El nombre del médico es obligatorio.")
        self.nombre = nombre_limpio
        especialidad_limpia = str(especialidad).strip()
        if not especialidad_limpia:
            raise ValueError("La especialidad del médico es obligatoria.")
        self.especialidad = especialidad_limpia
        self.registro_medico = str(registro_medico).strip()
        self.telefono = str(telefono).strip()
        estado_limpio = str(estado).strip()
        self.estado = estado_limpio if estado_limpio else "Activo"

    def to_dict(self) -> dict:
        return {
            "id_medico": self.id_medico,
            "nombre": self.nombre,
            "especialidad": self.especialidad,
            "registro_medico": self.registro_medico,
            "telefono": self.telefono,
            "estado": self.estado,
        }

    def __str__(self) -> str:
        return (
            f"Medico(id={self.id_medico}, nombre='{self.nombre}', "
            f"especialidad='{self.especialidad}', registro_medico='{self.registro_medico}', "
            f"telefono='{self.telefono}', estado='{self.estado}')"
        )
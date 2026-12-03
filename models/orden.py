class Orden:
    """Entidad Orden."""

    def __init__(
        self,
        id_paciente: int,
        id_medico: int,
        tipo_orden: str = "Médica",
        estado: str = "Pendiente",
        observacion: str = "",
        id_orden: int | None = None,
    ):
        self.id_orden = int(id_orden) if id_orden is not None else None
        self.id_paciente = int(id_paciente)
        self.id_medico = int(id_medico)
        tipo_limpio = str(tipo_orden).strip()
        self.tipo_orden = tipo_limpio if tipo_limpio else "Médica"
        estado_limpio = str(estado).strip()
        self.estado = estado_limpio if estado_limpio else "Pendiente"
        self.observacion = str(observacion).strip()

    def to_dict(self) -> dict:
        return {
            "id_orden": self.id_orden,
            "id_paciente": self.id_paciente,
            "id_medico": self.id_medico,
            "tipo_orden": self.tipo_orden,
            "estado": self.estado,
            "observacion": self.observacion,
        }

    def __str__(self) -> str:
        return (
            f"Orden(id={self.id_orden}, paciente={self.id_paciente}, "
            f"medico={self.id_medico}, tipo='{self.tipo_orden}', "
            f"estado='{self.estado}', observacion='{self.observacion}')"
        )
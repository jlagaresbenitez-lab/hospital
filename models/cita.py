class Cita:
    """Entidad Cita."""

    def __init__(
        self,
        id_paciente: int,
        id_medico: int,
        id_consultorio: int,
        motivo: str,
        id_cita: int | None = None,
    ):
        self.id_cita = int(id_cita) if id_cita is not None else None
        self.id_paciente = int(id_paciente)
        self.id_medico = int(id_medico)
        self.id_consultorio = int(id_consultorio)
        motivo_limpio = str(motivo).strip()
        if not motivo_limpio:
            raise ValueError("El motivo de la cita es obligatorio.")
        self.motivo = motivo_limpio

    def to_dict(self) -> dict:
        return {
            "id_cita": self.id_cita,
            "id_paciente": self.id_paciente,
            "id_medico": self.id_medico,
            "id_consultorio": self.id_consultorio,
            "motivo": self.motivo,
        }

    def __str__(self) -> str:
        return (
            f"Cita(id={self.id_cita}, paciente={self.id_paciente}, "
            f"medico={self.id_medico}, consultorio={self.id_consultorio}, "
            f"motivo='{self.motivo}')"
        )
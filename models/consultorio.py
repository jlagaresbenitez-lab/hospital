class Consultorio:
    """Entidad Consultorio."""

    def __init__(
        self,
        numero: str,
        piso: int,
        especialidad: str,
        estado: str = "Disponible",
        id_consultorio: int | None = None,
    ):
        self.id_consultorio = int(id_consultorio) if id_consultorio is not None else None
        numero_limpio = str(numero).strip()
        if not numero_limpio:
            raise ValueError("El número de consultorio es obligatorio.")
        self.numero = numero_limpio
        self.piso = int(piso)
        especialidad_limpia = str(especialidad).strip()
        if not especialidad_limpia:
            raise ValueError("La especialidad del consultorio es obligatoria.")
        self.especialidad = especialidad_limpia
        estado_limpio = str(estado).strip()
        self.estado = estado_limpio if estado_limpio else "Disponible"

    def to_dict(self) -> dict:
        return {
            "id_consultorio": self.id_consultorio,
            "numero": self.numero,
            "piso": self.piso,
            "especialidad": self.especialidad,
            "estado": self.estado,
        }

    def __str__(self) -> str:
        return (
            f"Consultorio(id={self.id_consultorio}, numero='{self.numero}', "
            f"piso={self.piso}, especialidad='{self.especialidad}', estado='{self.estado}')"
        )
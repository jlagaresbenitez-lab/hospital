class DetalleOrden:
    """Entidad DetalleOrden."""

    def __init__(
        self,
        id_orden: int,
        id_servicio: int,
        cantidad: int = 1,
        observacion: str = "",
        id_detalle_orden: int | None = None,
    ):
        self.id_detalle_orden = int(id_detalle_orden) if id_detalle_orden is not None else None
        self.id_orden = int(id_orden)
        self.id_servicio = int(id_servicio)
        cantidad_int = int(cantidad)
        if cantidad_int <= 0:
            raise ValueError("La cantidad del detalle de orden debe ser mayor que cero.")
        self.cantidad = cantidad_int
        self.observacion = str(observacion).strip()

    def to_dict(self) -> dict:
        return {
            "id_detalle_orden": self.id_detalle_orden,
            "id_orden": self.id_orden,
            "id_servicio": self.id_servicio,
            "cantidad": self.cantidad,
            "observacion": self.observacion,
        }

    def __str__(self) -> str:
        return (
            f"DetalleOrden(id={self.id_detalle_orden}, orden={self.id_orden}, "
            f"servicio={self.id_servicio}, cantidad={self.cantidad}, "
            f"observacion='{self.observacion}')"
        )
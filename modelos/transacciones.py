from pydantic import BaseModel


class TransaccionesBase(BaseModel):
    cantidad: int
    vr_unitario: float
    id_factura: int


class TransaccionesCrear(TransaccionesBase):
    pass

class TransaccionesEditar(TransaccionesBase):
    pass

class Transacciones(TransaccionesBase):
    id: int | None = None
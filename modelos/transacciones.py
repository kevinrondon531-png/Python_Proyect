from pydantic import BaseModel


class TransaccionesBase(BaseModel):
    cantidad: int
    vr_unitario: float


class TransaccionesCrear(TransaccionesBase):
    pass

class TransaccionesEditar(TransaccionesBase):
    pass

class Transacciones(TransaccionesBase):
    id: int | None = None
    id_factura: int | None = None  #aqui va la relacion con el modelo factura(solo un campo)
    #aqui va la relacion con el modelo factura(solo un campo)

from pydantic import BaseModel, computed_field
from modelos.transacciones import Transacciones
from modelos.clientes import Cliente
from datetime import datetime



class FacturaBase(BaseModel):
    fecha: str = datetime.now()
    cliente: Cliente
    transacciones: list[Transacciones] = []

    @computed_field
    @property
    def vr_total(self) -> float:
        #calcular(cantidad * vr_unitario)
        #consultaree el id de la factura
        factura_id_actual = getattr(self, 'id', None)
        total_factura = 0.0
        if not factura_id_actual or not self.transacciones:
            return 0.0
        #recorrer la lista de transacciones, segun la factura_id
        for transaccion in self.transacciones:
            if transaccion.id_factura == factura_id_actual:
                total_factura += transaccion.vr_unitario * transaccion.cantidad       
        return total_factura
    
class FacturaCrear(FacturaBase):
    pass

class FacturaEditar(FacturaBase):
    pass


class Factura(FacturaBase):
    id: int | None = None
from fastapi import APIRouter, HTTPException, status
from modelos.transacciones import Transacciones, TransaccionesCrear, TransaccionesEditar
from listas import lista_transacciones, lista_facturas

rutas_transacciones = APIRouter()
#lista_transacciones:list[Transacciones] = []





@rutas_transacciones.get("/transacciones/cliente/{cliente_id}", response_model=list[Transacciones])
async def Listar_Transacciones_Cliente():
    return lista_transacciones

@rutas_transacciones.get("/transacciones", response_model=list[Transacciones])
async def Listar_Transacciones(transacciones_id: int):
    for i, obj_transacciones in enumerate(lista_transacciones):
        if obj_transacciones.id == transacciones_id:
            return  obj_transacciones
 
#end point para listar una sola transaccion de un cliente en especifico
@rutas_transacciones.post("/transacciones/{factura_id}", response_model=Transacciones)
async def Crear_Transacciones(factura_id: int, datos_transacciones: TransaccionesCrear):
    #buscar la factura
    factura_encontrada = None
    for factura in lista_facturas:
        if factura.id == factura_id:
            factura_encontrada = factura
    #no existe la factura
    if not factura_encontrada:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"La factura con id {factura_id}, no existe")



    #validar datos de la transaccion
    transaccion_val = Transacciones.model_validate(datos_transacciones.model_dump())
    transaccion_val.id_factura = factura_id 
    factura_encontrada.transacciones.append(transaccion_val)
    #asignar el id de la factura a la transaccion
    #id de la transaccion
    transaccion_val.id = len(lista_transacciones) + 1
    #falta agregar la transaccion a la lista de transacciones
    lista_transacciones.append(transaccion_val)
    return transaccion_val


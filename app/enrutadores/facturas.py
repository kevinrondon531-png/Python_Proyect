from fastapi import APIRouter, HTTPException, status
from modelos.facturas import Factura, FacturaCrear, FacturaEditar
from listas import lista_Clientes, lista_facturas


rutas_facturas = APIRouter()


#lista_facturas:list[Factura] = []


# end point para obtener una sola factura por su id
@rutas_facturas.get("/facturas/{id_factura}", response_model=Factura)
async def Listar_Factura(id_factura: int):
    #recorrer la lista
    for i, obj_factura in enumerate(lista_facturas):
        if obj_factura.id == id_factura:
            return obj_factura
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"La factura con id {id_factura}, no existe")
 
 
# end point para listar las facturas de un cliente en especifico
@rutas_facturas.get("/facturas/cliente/{cliente_id}", response_model=list[Factura])
async def Listar_Facturas_Cliente(cliente_id: int):
    facturas_cliente = [obj_factura for obj_factura in lista_facturas if obj_factura.cliente_id == cliente_id]
    return facturas_cliente
        
 
# end point para crear una factura para un cliente en especifico
@rutas_facturas.post("/facturas/{Cliente_id}", response_model=Factura)
async def Crear_Factura(Cliente_id: int, datos_factura: FacturaCrear):
    #buscar el cliente
    cliente_encontrado = None
    for cliente in lista_Clientes:
        if cliente.id == Cliente_id:
            cliente_encontrado = cliente
    #mensaje si no existe el cliente
    if not cliente_encontrado:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"El cliente con id {Cliente_id}, no existe")
 
    #validar datos de la factura
    factura_val = Factura.model_validate(datos_factura.model_dump())
    factura_val.cliente = cliente_encontrado
    #id de la factura
    factura_val.id = len(lista_facturas) + 1
    lista_facturas.append(factura_val) 
    return factura_val




from fastapi import APIRouter, HTTPException, status
from modelos.clientes import Cliente, ClienteCrear, ClienteEditar
from listas import lista_Clientes
from conexion_bd import Sesion_dependencia


rutas_clientes = APIRouter() 
#lista_Clientes:list[Cliente] = []

# end point para listar todos los clientes 
@rutas_clientes.get("/clientes", response_model=list[Cliente])
async def Crear_Clientes():
    return lista_Clientes
 
# end point para obtener un solo cliente de la lista 
@rutas_clientes.get("/clientes/{cliente_id}", response_model=Cliente,)
async def listar_Cliente(cliente_id: int, mi_sesion: Sesion_dependencia):
    #recorrer la lista
    for i, obj_cliente in enumerate(lista_Clientes):
        if obj_cliente.id == cliente_id:
            return obj_cliente
    raise HTTPException(status_code=404, detail=f"El cliente con id {cliente_id}, no existe")
          
#end point para listar un solo cliente de la lista
@rutas_clientes.post("/clientes", response_model=Cliente)
async  def Crear_Cliente(datos_cliente: ClienteCrear, mi_sesion: Sesion_dependencia):
    Cliente_val = Cliente.model_validate(datos_cliente.model_dump())
    mi_sesion.add(Cliente_val)
    mi_sesion.commit()
    mi_sesion.refresh(Cliente_val)
    return Cliente_val
    
 
# end point para editar un cliente y agregar a la lista
@rutas_clientes.patch("/clientes/{cliente_id}", response_model=Cliente)
async def editar_cliente(cliente_id: int, datos_cliente: ClienteEditar):
    for i, obj_cliente in enumerate(lista_Clientes):
        if obj_cliente.id == cliente_id:
            #validar cliente
            Cliente_val = Cliente.model_validate(datos_cliente.model_dump())
            Cliente_val.id = cliente_id
            lista_Clientes[i] = Cliente_val
            return Cliente_val
    raise HTTPException(status_code=400, detail=f"El cliente con id {cliente_id}, no existe")
 
# endpoint eliminar cliente
@rutas_clientes.delete("/clientes/{cliente_id}", response_model=Cliente)
async def eliminar_cliente(cliente_id: int):
    for i, obj_cliente in enumerate(lista_Clientes):
        if obj_cliente.id == cliente_id:
            del lista_Clientes[i]
            return obj_cliente
    raise HTTPException(status_code=400, detail=f"El cliente con id {cliente_id}, no existe")
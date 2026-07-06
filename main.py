from fastapi import FastAPI, HTTPException, status
from modelos.clientes import Cliente, ClienteCrear, ClienteEditar
from modelos.facturas import Factura, FacturaCrear, FacturaEditar
from modelos.transacciones import Transacciones, TransaccionesCrear, TransaccionesEditar
 
app = FastAPI()
 
lista_Clientes:list[Cliente] = []  
lista_facturas:list[Factura] = []
lista_transacciones:list[Transacciones] = []
 
 
 
     
# end point para listar todos los clientes 
@app.get("/clientes", response_model=list[Cliente])
async def Crear_Clientes():
    return lista_Clientes
 
# end point para obtener un solo cliente de la lista 
@app.get("/clientes/{cliente_id}", response_model=Cliente)
async def listar_Cliente(cliente_id: int):
    #recorrer la lista
    for i, obj_cliente in enumerate(lista_Clientes):
        if obj_cliente.id == cliente_id:
            return obj_cliente
    raise HTTPException(status_code=404, detail=f"El cliente con id {cliente_id}, no existe")
          
#end point para listar un solo cliente de la lista
@app.post("/clientes", response_model=Cliente)
async  def Crear_Cliente(datos_cliente: ClienteCrear):
    Cliente_val = Cliente.model_validate(datos_cliente.model_dump())
    #generar el id
    id_cliente = len(lista_Clientes)+1
    Cliente_val.id = id_cliente
    lista_Clientes.append(Cliente_val)
    return Cliente_val
 
# end point para editar un cliente y agregar a la lista
@app.patch("/clientes/{cliente_id}", response_model=Cliente)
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
@app.delete("/clientes/{cliente_id}", response_model=Cliente)
async def eliminar_cliente(cliente_id: int):
    for i, obj_cliente in enumerate(lista_Clientes):
        if obj_cliente.id == cliente_id:
            del lista_Clientes[i]
            return obj_cliente
    raise HTTPException(status_code=400, detail=f"El cliente con id {cliente_id}, no existe")
 
 
#|||||||||||||||||||||||||||||||||||||||||
# end point para obtener una sola factura por su id
@app.get("/facturas/{id_factura}", response_model=Factura)
async def Listar_Factura(id_factura: int):
    #recorrer la lista
    for i, obj_factura in enumerate(lista_facturas):
        if obj_factura.id == id_factura:
            return obj_factura
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"La factura con id {id_factura}, no existe")
 
 
# end point para listar las facturas de un cliente en especifico
@app.get("/facturas/cliente/{cliente_id}", response_model=list[Factura])
async def Listar_Facturas_Cliente(cliente_id: int):
    facturas_cliente = [obj_factura for obj_factura in lista_facturas if obj_factura.cliente_id == cliente_id]
    return facturas_cliente
        
 
# end point para crear una factura para un cliente en especifico
@app.post("/facturas/{Cliente_id}", response_model=Factura)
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

# end point para listar todas las transacciones 
@app.get("/transacciones", response_model=list[Transacciones])
async def Listar_Clientes():
    return lista_transacciones
 
#||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
## end point para listar todos los transacciones de un cliente en especifico
@app.get("/transacciones/cliente/{cliente_id}", response_model=list[Transacciones])
async def Listar_Transacciones_Cliente():
    return lista_transacciones

@app.get("/transacciones", response_model=list[Transacciones])
async def Listar_Transacciones(transacciones_id: int):
    for i, obj_transacciones in enumerate(lista_transacciones):
        if obj_transacciones.id == transacciones_id:
            return  obj_transacciones
 
#end point para listar una sola transaccion de un cliente en especifico
@app.post("/transacciones/{factura_id}", response_model=Transacciones)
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
    #id de la factura
    transaccion_val.id = len(lista_transacciones) + 1
    return transaccion_val
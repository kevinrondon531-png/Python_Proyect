from fastapi import FastAPI, HTTPException, status
from modelos.clientes import Cliente, ClienteCrear, ClienteEditar
from modelos.facturas import Factura, FacturaCrear, FacturaEditar
from modelos.transacciones import Transacciones, TransaccionesCrear, TransaccionesEditar

app = FastAPI()

lista_Clientes:list[Cliente] = []  
lista_facturas:list[Factura] = []
lista_transacciones:list[Transacciones] = []



     
# end point para listar todos los clientes 
@app.get("/", response_model=list[Cliente])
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
@app.patch("/clientes/{Cliente_id}", response_model=Cliente)
async def editar_cliente(Cliente_id: int, datos_cliente: ClienteEditar):
    for i, obj_cliente in enumerate(lista_Clientes):
        if obj_cliente.id == Cliente_id:
            #validar cliente
            Cliente_val = Cliente.model_validate(datos_cliente.model_dump())
            Cliente_val.id = Cliente_id
            lista_Clientes[i] = Cliente_val
            return Cliente_val
    raise HTTPException(status_code=400, detail=f"El cliente con id {Cliente_id}, no existe")

# endpoint eliminar cliente
@app.delete("/clientes/{Cliente_id}", response_model=Cliente)
async def eliminar_cliente(Cliente_id: int):
    for i, obj_cliente in enumerate(lista_Clientes):
        if obj_cliente.id == Cliente_id:
            del lista_Clientes[i]
            return obj_cliente
    raise HTTPException(status_code=400, detail=f"El cliente con id {Cliente_id}, no existe")


#|||||||||||||||||||||||||||||||||||||||||
# end point para listar todas las facturas 
@app.get("/facturas/{id_factura}", response_model=list[Factura])
async def Listar_Facturas(id_factura: int):
    #recorrer la lista
    for i, obj_factura in enumerate(lista_facturas):
        if obj_factura.id == id_factura:
            return obj_factura
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"La factura con id {id_factura}, no existe")


# end point para listar las facturas de un cliente en especifico
@app.get("/facturas/{listar_id}", response_model=list[Factura])
async def Listar_Facturas(listar_id: int):
    for i, obj_factura in enumerate(lista_facturas):
        if obj_factura.id == listar_id:
            return  obj_factura
    raise HTTPException(status_code=404, detail=f"La factura con id {listar_id}, no existe")
        

# end point para listar una sola factura de un cliente en especifico
@app.post("/facturas/{facturas_id}", response_model=Factura)
async def Factura_Cliente (datos_factura: FacturaCrear):
    Factura_val = Factura.model_validate(datos_factura.model_dump())
    lista_facturas.append(Factura_val)
    return Factura_val

# end point para listar todos los clientes 
@app.get("/", response_model=list[Transacciones])
async def Listar_Clientes():
    return lista_transacciones

#||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
## end point para listar todos los transacciones de un cliente en especifico
@app.get("/transacciones/{transacciones_id}/", response_model=list[Transacciones])
async def Listar_Transacciones(transacciones_id: int):
    for i, obj_transacciones in enumerate(lista_transacciones):
        if obj_transacciones.id == transacciones_id:
            return  obj_transacciones

#end point para listar una sola transaccion de un cliente en especifico
@app.post("/transacciones/{transacciones_id}", response_model=Transacciones)
async def transacciones_Cliente (datos_transacciones: Transacciones):
    Transacciones_val = Transacciones.model_validate(datos_transacciones.model_dump())
    lista_transacciones.append(Transacciones_val)
    return Transacciones_val




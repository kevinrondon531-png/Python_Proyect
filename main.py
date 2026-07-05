from fastapi import FastAPI
from modelos.clientes import Cliente, ClienteCrear

app = FastAPI()

lista_Clientes:list[Cliente] = []  



     
# end point para listar todos los clientes 
@app.get("/", response_model=list[Cliente])
def Listar_Clientes():
    return lista_Clientes

# end point para obtener un solo cliente de la lista 
@app.get("/clientes/{cliente_id}", response_model=Cliente)
def Crear_Clientes(cliente_id: int):
    #recorrer la lista
    for i, obj_cliente in enumerate(lista_Clientes):
        if obj_cliente.get("id") == cliente_id:
            return obj_cliente
          
#end point para listar un solo cliente de la lista
@app.post("/clientes", response_model=Cliente)
def Crear_Cliente(datos_cliente: ClienteCrear):
    Cliente_val = Cliente.model_validate(datos_cliente.model_dump())
    lista_Clientes.append(Cliente_val)
    return Cliente_val 
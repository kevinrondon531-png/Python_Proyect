from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

lista_Clientes:list[Cliente] = []  


#crear el modelo clientes(id, nombre, email, descripcion)
class Cliente(BaseModel): 
    id: int
    nombre: str
    email: str
    descripcion: str
     
# end point para listar todos los clientes 
@app.get("/")
def Listar_Clientes():
    return lista_Clientes

# end point para obtener un solo cliente de la lista 
@app.get("/clientes/{cliente_id}")
def Crear_Clientes(cliente_id: int):
    #recorrer la lista
    for i, obj_cliente in enumerate(lista_Clientes):
        if obj_cliente.get("id") == cliente_id:
            return obj_cliente
          
#end point para listar un solo cliente de la lista
@app.post("/clientes")
def Crear_Cliente(datos_cliente: Cliente):
    lista_Clientes.append(datos_cliente)
    return datos_cliente
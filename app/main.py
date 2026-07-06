from fastapi import FastAPI, HTTPException, status
from enrutadores.clientes import rutas_clientes
from enrutadores.facturas import rutas_facturas
from enrutadores.transacciones import rutas_transacciones

app = FastAPI()

 
#incluir ruta de clientes
app.include_router(rutas_clientes, tags=["Clientes"])
#incluir ruta de facturas
app.include_router(rutas_facturas, tags=["Facturas"]) 
#incluir ruta de transacciones
app.include_router(rutas_transacciones, tags=["Transacciones"])

 
 


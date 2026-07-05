from fastapi import FastAPI

app = FastAPI()

# end point
@app.get("/")
def inicio():
    return {"message": "Bienvenido a la API de FastAPI"}
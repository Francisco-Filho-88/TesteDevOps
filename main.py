from fastapi import FastAPI

app = FastAPI()

@app.get("/helloWorld")
async def root():
    return {"message": "Hello World"}

@app.get("/funcaoteste")
async def funcaoteste():
    return {"teste": "deu certo"}

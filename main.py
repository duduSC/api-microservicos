from fastapi import FastAPI, HTTPException
import httpx
app = FastAPI(
    title="Api da aula de api's e microserviços",
    description="testando a api",
    version= "0.0.1"
)
dog_ceo = "https://dog.ceo/api"

@app.get("/api/v1/cachorro")
async def get_cachorro():
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{dog_ceo}/breeds/list/all")
        if response.status_code != 200:
            print("Deu ruim")
            raise HTTPException(status_code=503,detail="Erro na api dog")
        data = response.json()
        
        
        return (data['message'])
from fastapi import FastAPI
from pydantic import BaseModel
from vectors.chromadb_client import ( 
    get_or_create_collection,
    setup_collection 
)


app = FastAPI()

knowledge_base = get_or_create_collection()




def get_context(user_query):
    context = knowledge_base.query(
        query_texts=[user_query],
        n_results=1,
        include=["documents", "metadatas"]
    )
    return context


@app.get("/api/test")
def test_api():
    return {"message": "Hello, FastAPI!"}


@app.get("/api/create")
def create_embed():
    setup_collection()
    return {"message": "Embedding successfully created"}



class Chat(BaseModel):
    message: str

@app.post("/api/chat")
async def chat(chat: Chat):
    context = get_context(chat.message)
    return {"message": context}



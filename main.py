from fastapi import FastAPI
from langchain_ollama import ChatOllama

from models.InputModel import InputModel
from models.OutputModel import OutputModel

app = FastAPI()

llm = ChatOllama(model="llama3.2", temperature=0)

SYSTEM_PROMPT = "You are a professional chef who knows everything about food."

@app.post("/sendmessage", response_model=OutputModel)
def send_message(body: InputModel):
    messages = [
        ("system", SYSTEM_PROMPT),
        ("user", body.request),
    ]
    ai_msg = llm.invoke(messages)
    return OutputModel(response=ai_msg.content)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
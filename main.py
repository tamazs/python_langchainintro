from fastapi import FastAPI
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from models.InputModel import InputModel
from models.OutputModel import OutputModel

app = FastAPI()

math_llm = ChatOllama(model="deepseek-r1:1.5b", temperature=0)
info_llm = ChatOllama(model="llama3.2", temperature=0)

parser = StrOutputParser()

# ---- Prompts ----
math_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a math tutor. Solve the problem step by step and give the final answer clearly. Do not use markdown formatting, bullet points, or bold text. Plain text only."
     ),
    ("user",
     "{person_name} has {quantity} {fruit}s. "
     "They give {give_away} to {recipient_name}. "
     "How many {fruit}s does {person_name} have left?")
])

info_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a professional nutritionist and chef with deep knowledge of fruits. "
     "Always respond with structured information covering: taste, nutrition, and common uses. "
     "Be specific and factual. "
     "Do not use markdown formatting, bullet points, or bold text. Plain text only."
     ),
    ("user",
     "Give me detailed information about the following fruit: {fruit}")
])

# ---- Chains ----
math_chain = math_prompt | math_llm | parser
info_chain = info_prompt | info_llm | parser

@app.post("/fruit", response_model=OutputModel)
def get_fruit_info(body: InputModel):
    math_result = math_chain.invoke({
        "fruit": body.fruit,
        "quantity": body.quantity,
        "give_away": body.give_away,
        "person_name": body.person_name,
        "recipient_name": body.recipient_name
    })

    info_result = info_chain.invoke({
        "fruit": body.fruit
    })

    return OutputModel(
        math_response=math_result,
        fruit_info=info_result
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
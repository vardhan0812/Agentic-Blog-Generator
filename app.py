import uvicorn
from fastapi import FastAPI,Request
from src.graphs.graph_builder import GraphBuilder
from src.llms.groq_llm import GroqLLM

import os
from dotenv import load_dotenv
load_dotenv()

langchain_api_key = os.getenv("LANGCHAIN_API_KEY")
if not langchain_api_key:
    raise ValueError("LANGCHAIN_API_KEY is not set")

os.environ["LANGSMITH_API_KEY"] = langchain_api_key

##API's
app = FastAPI()
@app.post("/blogs")
async def create_blogs(request:Request):
    data = await request.json()
    topic = data.get("topic","")

    ##get the llm object
    groqllm = GroqLLM()
    llm=groqllm.get_llm()

    ##get the graph
    graph_builder = GraphBuilder(llm)
    if topic:
        graph = graph_builder.setup_graph(usecase = "topic")
        state = graph.invoke({"topic": topic}) #type:ignore
    
    return {"data":state}

if __name__ == "__main__":
    uvicorn.run("app:app",host="0.0.0.0",port=8000,reload=True)





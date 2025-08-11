from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import AgentState, DoctorAppointmentAgent
from langchain_core.messages import HumanMessage
import os
import certifi


os.environ["SSL_CERT_FILE"] = certifi.where()


app = FastAPI()

# Add CORS middleware to allow requests from React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite default port
        "http://127.0.0.1:5173", 
        "http://localhost:3000",  # Alternative React port
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Define Pydantic model to accept request body
class UserQuery(BaseModel):
    id_number: int
    messages: str

agent = DoctorAppointmentAgent()

@app.post("/execute")
def execute_agent(user_input: UserQuery):
    app_graph = agent.workflow()
    
    # Prepare agent state as expected by the workflow
    input = [
        HumanMessage(content=user_input.messages)
    ]
    query_data = AgentState({
        "messages": input,
        "id_number": user_input.id_number,
        "next": "",
        "query": "",
        "current_reasoning": "",
    })
    #config = {"configurable": {"thread_id": "1", "recursion_limit": 100}}  

    response = app_graph.invoke(query_data,config={"recursion_limit": 20})
    return {"messages": response["messages"]}

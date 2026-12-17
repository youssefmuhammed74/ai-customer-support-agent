from fastapi import FastAPI , HTTPException
from pydantic import BaseModel , Field

from backend.agent import chat_with_agent


app = FastAPI (
    title = 'AI Customer Support API',
    description="API powered by an AI customer support agent",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    thread_id: str = Field(min_length=1)

class ChatResponse(BaseModel):
    answer:str
    thread_id:str

@app.get("/")

def home():
    return {
        "message":"AI Customer Support API is running!"
    }
@app.post("/chat",response_model=ChatResponse)

def chat(request: ChatRequest):

    try:
        answer = chat_with_agent(
            request.message , 
            request.thread_id
        )

        return ChatResponse (
            answer = answer ,
            thread_id = request.thread_id
        )
    except Exception as error :
        raise HTTPException(
            status_code = 500 ,
            detail = "An error occurred while processing your request."
        )

# Temporary ticket storage for development
support_tickets = []


class HandoffRequest(BaseModel):
    thread_id: str = Field(min_length=1)
    reason: str = Field(min_length=1)


@app.post("/handoff")
def create_handoff(request: HandoffRequest):

    ticket = {
        "ticket_id": len(support_tickets) + 1,
        "thread_id": request.thread_id,
        "reason": request.reason,
        "status": "pending"
    }

    support_tickets.append(ticket)

    return {
        "message": "Your request has been sent to human support.",
        "ticket": ticket
    }

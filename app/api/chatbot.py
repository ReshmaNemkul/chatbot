from fastapi import APIRouter
from pydantic import BaseModel

from app.chatbot.parser import parse_message
from app.chatbot.response_generator import generate_response

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@router.post("/", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    user_message = request.message.strip()
    print("DEBUG: /chat endpoint received:", user_message)

    # Step 1: Parse message (intent + entities)
    parsed_data = parse_message(user_message)
    
    # Step 2: Add original message for fallback FAQ matching
    parsed_data["original_message"] = user_message

    # Step 3: Generate response (either FAQ or price prediction)
    reply = generate_response(parsed_data)

    # Step 4: Return proper response object
    return ChatResponse(response=reply)

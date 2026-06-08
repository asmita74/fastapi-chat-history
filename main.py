from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

# Store chat history
chat_history = []

# Request body model
class ChatMessage(BaseModel):
    message: str

# POST endpoint
@app.post("/chat")
def chat(data: ChatMessage):

    # Create message object
    new_message = {
        "message": data.message,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    # Store message in list
    chat_history.append(new_message)

    # Return full history
    return {
        "chat_history": chat_history
    }
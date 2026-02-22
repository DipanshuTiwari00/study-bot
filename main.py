from fastapi import FastAPI
from pymongo import MongoClient
import uvicorn

app = FastAPI()

# MongoDB Connection (Apna URI yaha paste karo)
client = MongoClient("mongodb+srv://tiwaridipanshu607_db_user:Dipanshu123@cluster0.i9owxmt.mongodb.net/?appName=Cluster0")
db = client["studybot_db"]
collection = db["chat_history"]

@app.get("/")
def home():
    return {"message": "Study Bot is running"}

@app.post("/chat")
def chat(user_input: str):

    # Previous chats fetch
    previous_chats = collection.find().sort("_id", -1).limit(5)

    context = ""
    for chat in previous_chats:
        context += f"User: {chat['user_message']}\nBot: {chat['bot_response']}\n"

    # Simple bot reply (abhi dummy)
    bot_reply = f"You asked: {user_input}"

    # Save to MongoDB
    collection.insert_one({
        "user_message": user_input,
        "bot_response": bot_reply
    })

    return {"reply": bot_reply}
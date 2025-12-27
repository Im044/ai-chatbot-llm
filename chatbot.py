from fastapi import FastAPI, WebSocket
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from typing import List
import json

app = FastAPI(title="AI Chatbot LLM")

class AIChat:
    def __init__(self):
        self.memory = ConversationBufferMemory()
        self.conversation_history: List[dict] = []
        self.supported_models = ['gpt-4', 'claude-3', 'llama-2']
        self.current_model = 'gpt-4'
    
    def set_model(self, model_name: str):
        if model_name not in self.supported_models:
            raise ValueError(f"Model {model_name} not supported")
        self.current_model = model_name
    
    def chat(self, message: str) -> dict:
        try:
            # Store message in history
            self.conversation_history.append({
                'role': 'user',
                'content': message,
                'model': self.current_model
            })
            
            # Simulate response
            response = f"Response from {self.current_model} to: {message}"
            
            self.conversation_history.append({
                'role': 'assistant',
                'content': response
            })
            
            return {
                'status': 'success',
                'response': response,
                'model': self.current_model,
                'conversation_length': len(self.conversation_history)
            }
        except Exception as e:
            return {'status': 'error', 'message': str(e)}
    
    def get_history(self):
        return self.conversation_history
    
    def clear_history(self):
        self.conversation_history = []
        self.memory.clear()

chatbot = AIChat()

@app.get('/health')
async def health():
    return {'status': 'healthy', 'model': chatbot.current_model}

@app.post('/chat')
async def send_message(message: str):
    return chatbot.chat(message)

@app.get('/models')
async def list_models():
    return {'models': chatbot.supported_models, 'current': chatbot.current_model}

@app.get('/history')
async def get_conversation_history():
    return {'history': chatbot.get_history()}

@app.post('/clear')
async def clear_history():
    chatbot.clear_history()
    return {'status': 'cleared'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8001)

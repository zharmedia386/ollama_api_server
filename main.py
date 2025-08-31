from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import ollama
import json

app = FastAPI()

class GenerateRequest(BaseModel):
    prompt: str
    is_streaming: bool = False

@app.post("/generate")
def generate(request: GenerateRequest):
    if request.is_streaming:
        def generate_stream():
            for chunk in ollama.chat(model="llama3.1", messages=[{"role": "user", "content": request.prompt}], stream=True):
                yield f"data: {json.dumps({'response': chunk['message']['content']})}\n\n"
        
        return StreamingResponse(generate_stream(), media_type="text/plain")
    else:
        response = ollama.chat(model="llama3.1", messages=[{"role": "user", "content": request.prompt}])
        return {"response": response["message"]["content"]}

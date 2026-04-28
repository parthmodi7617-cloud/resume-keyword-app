from fastapi import FastAPI
from fastapi.responses import RedirectResponse
import uvicorn

app = FastAPI()

# Redirect root to your deployed Render app
@app.get("/")
def home():
    return RedirectResponse("https://semantic-resume-keyword-extraction-skill.onrender.com")


# Optional: run using python main.py
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
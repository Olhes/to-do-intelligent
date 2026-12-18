import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
from modules.auth.routes import router as auth_router
from modules.tts.routes import router as tts_router
from modules.assistant.api_routes import router as assistant_router
from modules.tasks.api_routes import router as tasks_router

load_dotenv()

app = FastAPI(
    title="Todo Inteligente API",
    description="API backend para la aplicación de tareas con IA",
    version="1.0.0"
)

# Configurar CORS para permitir peticiones desde Next.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # URL del frontend Next.js
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rutas de autenticación
app.include_router(auth_router, prefix="/api")

# Incluir rutas de TTS
app.include_router(tts_router, prefix="/api")

# Incluir rutas del asistente
app.include_router(assistant_router, prefix="/api")

# Incluir rutas de tareas
app.include_router(tasks_router, prefix="/api")

# Servir archivos estáticos (audio)
os.makedirs("static/audio", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    return {
        "message": "Todo Inteligente API",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "api_server:app",
        host="0.0.0.0",
        port=int(os.getenv("API_PORT", 8000)),
        reload=True
    )

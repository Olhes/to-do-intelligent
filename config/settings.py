import os
from dotenv import load_dotenv

# Forzar uso solo del archivo .env, ignorando variables del sistema
load_dotenv(override=True)


class Settings:
    """Configuración centralizada de la aplicación"""
    
    # API Keys
    COHERE_API_KEY: str = os.getenv('COHERE_API_KEY', '')
    ELEVENLABS_API_KEY: str = os.getenv('ELEVENLABS_API_KEY', '')

    # Database
    DB_TYPE: str = os.getenv('DB_TYPE', 'sqlite')  # 'sqlite' or 'postgresql'
    DB_NAME: str = os.getenv('DB_NAME', 'todo.db')
    DB_HOST: str = os.getenv('DB_HOST', 'localhost')
    DB_PORT: str = os.getenv('DB_PORT', '5432')
    DB_USER: str = os.getenv('DB_USER', '')
    DB_PASSWORD: str = os.getenv('DB_PASSWORD', '')
    DATABASE_URL: str = os.getenv('DATABASE_URL', 'sqlite:///todo.db')
    
    # Streamlit
    PAGE_TITLE: str = "Todo Inteligente"
    PAGE_ICON: str = "🎋"
    LAYOUT: str = "wide"
    
    # Cohere Model
    COHERE_MODEL: str = "command-a-03-2025"
    
    # TTS
    TTS_LANG: str = 'es'
    TTS_SLOW: bool = False


settings = Settings()

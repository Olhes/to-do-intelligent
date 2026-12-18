from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config.settings import settings
import os
import sqlite3




DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///todo.db"
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Importar psycopg2 solo si se usa PostgreSQL
if settings.DB_TYPE == 'postgresql':
    try:
        import psycopg2
    except ImportError:
        raise ImportError("psycopg2-binary is required for PostgreSQL. Install it with: pip install psycopg2-binary")


class DatabaseConnection:
    """Gestor de conexión a la base de datos (SQLite o PostgreSQL)"""
    
    def __init__(self):
        self.db_type = settings.DB_TYPE
    
    def get_connection(self):
        """Obtiene una conexión a la base de datos según el tipo configurado"""
        if self.db_type == 'postgresql':
            # Importar psycopg2 aquí para evitar error cuando se usa SQLite
            import psycopg2
            if settings.DATABASE_URL:
                return psycopg2.connect(settings.DATABASE_URL)
            else:
                return psycopg2.connect(
                    host=settings.DB_HOST,
                    port=settings.DB_PORT,
                    database=settings.DB_NAME,
                    user=settings.DB_USER,
                    password=settings.DB_PASSWORD
                )
        else:
            # SQLite (default)
            return sqlite3.connect(settings.DB_NAME)
    
    def init_db(self):
        """Inicializa la base de datos.
        
        Para PostgreSQL, las tablas se crean via init.sql en Docker.
        Para SQLite, se crean las tablas aquí.
        """
        if self.db_type == 'sqlite':
            self._init_sqlite()
        # Para PostgreSQL, las tablas se crean via init.sql en docker-compose
    
    def _init_sqlite(self):
        """Inicializa tablas para SQLite"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                category TEXT,
                priority TEXT,
                urgency TEXT,
                importance TEXT DEFAULT 'Importante',
                is_reminder BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                deadline TIMESTAMP
            )
        ''')
        
        # Agregar columna importance si no existe (para migración)
        cursor.execute("PRAGMA table_info(tasks)")
        columns = [column[1] for column in cursor.fetchall()]
        if 'importance' not in columns:
            cursor.execute('ALTER TABLE tasks ADD COLUMN importance TEXT DEFAULT "Importante"')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT UNIQUE NOT NULL,
                value TEXT NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()

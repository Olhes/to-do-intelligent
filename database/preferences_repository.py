import sqlite3
from config.settings import settings


class PreferencesRepository:
    """Repositorio para gestionar preferencias de usuario"""
    
    def __init__(self, user_id: int = None):
        self.db_type = settings.DB_TYPE
        self.user_id = user_id  # Para PostgreSQL con multi-usuario
    
    def get_connection(self):
        """Obtiene una conexión a la base de datos según el tipo"""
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
            return sqlite3.connect(settings.DB_NAME)
    
    def save_preference(self, key: str, value: str) -> bool:
        """Guarda o actualiza una preferencia de usuario"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            if self.db_type == 'postgresql':
                if self.user_id:
                    cursor.execute('''
                        INSERT INTO user_preferences (user_id, key, value)
                        VALUES (%s, %s, %s)
                        ON CONFLICT (user_id, key) DO UPDATE SET value = %s, updated_at = CURRENT_TIMESTAMP
                    ''', (self.user_id, key, value, value))
                else:
                    # Fallback sin user_id para compatibilidad
                    cursor.execute('''
                        INSERT INTO user_preferences (user_id, key, value)
                        VALUES (1, %s, %s)
                        ON CONFLICT (user_id, key) DO UPDATE SET value = %s, updated_at = CURRENT_TIMESTAMP
                    ''', (key, value, value))
            else:
                # SQLite
                cursor.execute('''
                    INSERT INTO user_preferences (key, value)
                    VALUES (?, ?)
                    ON CONFLICT(key) DO UPDATE SET value = ?, updated_at = CURRENT_TIMESTAMP
                ''', (key, value, value))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error guardando preferencia: {e}")
            return False
        finally:
            conn.close()
    
    def get_preference(self, key: str, default: str = None) -> str:
        """Obtiene una preferencia de usuario"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            if self.db_type == 'postgresql':
                if self.user_id:
                    cursor.execute('SELECT value FROM user_preferences WHERE user_id = %s AND key = %s', (self.user_id, key))
                else:
                    cursor.execute('SELECT value FROM user_preferences WHERE user_id = 1 AND key = %s', (key,))
            else:
                cursor.execute('SELECT value FROM user_preferences WHERE key = ?', (key,))
            
            result = cursor.fetchone()
            return result[0] if result else default
        except Exception as e:
            print(f"Error obteniendo preferencia: {e}")
            return default
        finally:
            conn.close()
    
    def delete_preference(self, key: str) -> bool:
        """Elimina una preferencia de usuario"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            if self.db_type == 'postgresql':
                if self.user_id:
                    cursor.execute('DELETE FROM user_preferences WHERE user_id = %s AND key = %s', (self.user_id, key))
                else:
                    cursor.execute('DELETE FROM user_preferences WHERE user_id = 1 AND key = %s', (key,))
            else:
                cursor.execute('DELETE FROM user_preferences WHERE key = ?', (key,))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error eliminando preferencia: {e}")
            return False
        finally:
            conn.close()

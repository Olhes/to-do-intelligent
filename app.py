import streamlit as st
import sqlite3
from datetime import datetime
import os
from dotenv import load_dotenv
import openai
import json

load_dotenv()

# Configuración de la página
st.set_page_config(
    page_title="Todo Inteligente",
    page_icon="🎋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS para estética de paz/calma
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .postit {
        background: linear-gradient(135deg, #fff9c4 0%, #fff59d 100%);
        border-radius: 10px;
        padding: 20px;
        margin: 10px;
        box-shadow: 3px 3px 10px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
        min-height: 150px;
    }
    
    .postit:hover {
        transform: translateY(-5px);
        box-shadow: 5px 5px 15px rgba(0,0,0,0.2);
    }
    
    .postit-urgent {
        background: linear-gradient(135deg, #ffcdd2 0%, #ef9a9a 100%);
    }
    
    .postit-important {
        background: linear-gradient(135deg, #ffe0b2 0%, #ffcc80 100%);
    }
    
    .postit-normal {
        background: linear-gradient(135deg, #c8e6c9 0%, #a5d6a7 100%);
    }
    
    .postit-reminder {
        background: linear-gradient(135deg, #e1bee7 0%, #ce93d8 100%);
    }
    
    .section-title {
        font-size: 2em;
        color: #37474f;
        margin-bottom: 20px;
        text-align: center;
    }
    
    .chat-container {
        background: white;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .agent-message {
        background: #e3f2fd;
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #ff8a80 0%, #ff5252 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 8px 16px;
        font-size: 14px;
        transition: all 0.3s ease;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #ff5252 0%, #ff1744 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    .delete-button {
        margin-top: 10px;
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# Título de la aplicación
st.markdown("<h1 style='text-align: center; color: #37474f;'>🎋 Todo Inteligente</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #78909c;'>Organiza tu vida con paz mental</p>", unsafe_allow_html=True)

# Función para inicializar la base de datos
def init_db():
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            category TEXT,
            priority TEXT,
            urgency TEXT,
            is_reminder BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            deadline TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Función para analizar tarea con LLM
def analyze_task_with_llm(task_text):
    """Analiza la tarea usando GPT para extraer categoría, prioridad y urgencia"""
    try:
        client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        prompt = f"""
        Analiza la siguiente tarea y clasifícala de manera estricta:
        
        Tarea: "{task_text}"
        
        REGLAS DE CLASIFICACIÓN:
        
        URGENCIA - "Urgente" SIEMPRE que:
        - Mencione "hoy", "mañana", "ahora", "ya", "inmediato"
        - Tenga plazos específicos: "antes de las X", "para el día X"
        - Use palabras fuertes: "urgente", "importante", "necesito", "tengo que"
        - Indique consecuencias negativas: "si no lo hago...", "el jefe se enojará"
        
        URGENCIA - "Normal" cuando:
        - Sea algo general sin fecha específica
        - Use palabras suaves: "quizás", "algún día", "me gustaría"
        - Sea un recordatorio simple
        
        PRIORIDAD - "Alta" cuando sea urgente + importante
        PRIORIDAD - "Media" cuando tenga fecha pero no crítico
        PRIORIDAD - "Baja" cuando sea algo opcional
        
        CATEGORÍA: Trabajo/Casa/Compras/Salud/Finanzas/Otro
        RECORDATORIO: true si empieza con "recordar", "recordatorio", "no olvidar"
        
        Responde SOLO con un JSON con este formato:
        {{
            "category": "Trabajo/Casa/Compras/Salud/Finanzas/Otro",
            "priority": "Alta/Media/Baja",
            "urgency": "Urgente/Normal",
            "is_reminder": true/false,
            "deadline": "fecha si se menciona, null si no"
        }}
        
        Sé estricto: si hay cualquier indicio de urgencia, clasifícalo como "Urgente".
        """
        
        response = client.chat.completions.create(
            model=os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo'),
            messages=[
                {"role": "system", "content": "Eres un clasificador de tareas estricto. TIENES que detectar urgencia cuando haya indicadores de tiempo inmediato, plazos, o consecuencias negativas. No seas conservador: si hay duda, clasifica como Urgente."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
        
    except Exception as e:
        st.warning(f"Usando clasificación local (Error GPT: {e})")
        return analyze_task_local(task_text)

# Función de clasificación local (respaldo)
def analyze_task_local(task_text):
    """Clasificación local usando reglas básicas"""
    task_lower = task_text.lower()
    
    # Palabras de urgencia
    urgent_keywords = ['hoy', 'mañana', 'ahora', 'ya', 'inmediato', 'urgente', 'antes de', 
                      'tengo que', 'necesito', 'para el', 'deadline', 'plazo']
    
    # Palabras de recordatorio
    reminder_keywords = ['recordar', 'recordatorio', 'no olvidar', 'acordarse']
    
    # Categorías
    categories = {
        'trabajo': ['trabajo', 'oficina', 'jefe', 'reunión', 'reporte', 'proyecto', 'cliente'],
        'casa': ['casa', 'limpiar', 'cocinar', 'lavar', 'ordenar', 'habitación'],
        'compras': ['comprar', 'supermercado', 'tienda', 'mercado', 'compras'],
        'salud': ['salud', 'médico', 'cita', 'medicina', 'ejercicio', 'gimnasio'],
        'finanzas': ['pagar', 'factura', 'dinero', 'banco', 'cuenta', 'impuesto']
    }
    
    # Detectar urgencia
    is_urgent = any(keyword in task_lower for keyword in urgent_keywords)
    
    # Detectar recordatorio
    is_reminder = any(keyword in task_lower for keyword in reminder_keywords)
    
    # Detectar categoría
    category = "Otro"
    for cat, keywords in categories.items():
        if any(keyword in task_lower for keyword in keywords):
            category = cat.capitalize()
            break
    
    # Determinar prioridad
    if is_urgent:
        priority = "Alta"
    elif any(word in task_lower for word in ['me gustaría', 'quizás', 'algún día']):
        priority = "Baja"
    else:
        priority = "Media"
    
    # Urgencia
    urgency = "Urgente" if is_urgent else "Normal"
    
    return {
        "category": category,
        "priority": priority,
        "urgency": urgency,
        "is_reminder": is_reminder,
        "deadline": None
    }

# Función para guardar tarea
def save_task(task_data):
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO tasks (content, category, priority, urgency, is_reminder, deadline)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        task_data['content'],
        task_data['category'],
        task_data['priority'],
        task_data['urgency'],
        task_data['is_reminder'],
        task_data['deadline']
    ))
    conn.commit()
    conn.close()

# Función para eliminar tarea
def delete_task(task_id):
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()

# Función para obtener tareas por urgencia
def get_tasks_by_urgency():
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    
    urgent_tasks = c.execute('SELECT * FROM tasks WHERE urgency = "Urgente" ORDER BY created_at DESC').fetchall()
    normal_tasks = c.execute('SELECT * FROM tasks WHERE urgency = "Normal" ORDER BY created_at DESC').fetchall()
    
    conn.close()
    return urgent_tasks, normal_tasks

# Función para generar resumen con el agente
def generate_summary():
    """Genera un resumen conversacional de las tareas pendientes"""
    try:
        conn = sqlite3.connect('tasks.db')
        c = conn.cursor()
        tasks = c.execute('SELECT content, priority, urgency, deadline FROM tasks').fetchall()
        conn.close()
        
        if not tasks:
            return "¡Hola! No tienes tareas pendientes. ¡Disfruta tu día tranquilo! 🌸"
        
        tasks_text = "\n".join([f"- {t[0]} (Prioridad: {t[1]}, Urgencia: {t[2]})" for t in tasks])
        
        client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        prompt = f"""
        Eres un asistente tranquilo y pacífico. Resume las siguientes tareas de manera conversacional y calmada:
        
        {tasks_text}
        
        Hazlo en máximo 3 párrafos, con un tono relajante y motivador.
        """
        
        response = client.chat.completions.create(
            model=os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo'),
            messages=[
                {"role": "system", "content": "Eres un asistente tranquilo y motivador."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"Hola, tienes {len(tasks)} tareas pendientes. ¡Vamos paso a paso! 🌿"

# Inicializar base de datos
init_db()

# Sidebar para entrada de tareas
with st.sidebar:
    st.markdown("### ✨ Nueva Tarea")
    
    task_input = st.text_area(
        "Escribe tu tarea...",
        placeholder="Ej: Tengo que terminar el reporte antes de las 5pm...",
        height=100
    )
    
    if st.button("🌟 Analizar y Agregar", type="primary"):
        if task_input:
            with st.spinner("Analizando tu tarea..."):
                analysis = analyze_task_with_llm(task_input)
                
                task_data = {
                    'content': task_input,
                    'category': analysis['category'],
                    'priority': analysis['priority'],
                    'urgency': analysis['urgency'],
                    'is_reminder': analysis['is_reminder'],
                    'deadline': analysis['deadline']
                }
                
                save_task(task_data)
                st.success("✅ Tarea agregada y clasificada!")
                st.rerun()
        else:
            st.warning("Por favor escribe una tarea")

# Área del agente conversacional
st.markdown("### 🤖 Tu Asistente Personal")
with st.container():
    if st.button("🗣️ Hablar con mi asistente"):
        with st.spinner("Tu asistente está pensando..."):
            summary = generate_summary()
            st.markdown(f"""
            <div class="chat-container">
                <div class="agent-message">
                    <strong>🌿 Asistente:</strong><br>
                    {summary}
                </div>
            </div>
            """, unsafe_allow_html=True)

# Secciones de tareas
urgent_tasks, normal_tasks = get_tasks_by_urgency()

# Sección de tareas urgentes
if urgent_tasks:
    st.markdown("<h2 class='section-title'>🔥 Urgente</h2>", unsafe_allow_html=True)
    cols = st.columns(min(3, len(urgent_tasks)))
    
    for idx, task in enumerate(urgent_tasks):
        with cols[idx % 3]:
            priority_class = 'postit-urgent' if task[3] == 'Urgente' else 'postit-important'
            st.markdown(f"""
            <div class="postit {priority_class}">
                <h4>{task[1]}</h4>
                <p>{task[2]}</p>
                <small>📅 {task[6]}</small>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"🗑️ Eliminar", key=f"urgent_{task[0]}", use_container_width=True):
                delete_task(task[0])
                st.success("✅ Tarea eliminada")
                st.rerun()

# Sección de tareas normales
if normal_tasks:
    st.markdown("<h2 class='section-title'>🌿 Normal</h2>", unsafe_allow_html=True)
    cols = st.columns(min(3, len(normal_tasks)))
    
    for idx, task in enumerate(normal_tasks):
        with cols[idx % 3]:
            reminder_class = 'postit-reminder' if task[5] else 'postit-normal'
            st.markdown(f"""
            <div class="postit {reminder_class}">
                <h4>{task[1]}</h4>
                <p>{task[2]}</p>
                <small>📅 {task[6]}</small>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"🗑️ Eliminar", key=f"normal_{task[0]}", use_container_width=True):
                delete_task(task[0])
                st.success("✅ Tarea eliminada")
                st.rerun()

# Sección de recordatorios
reminder_tasks = []
conn = sqlite3.connect('tasks.db')
c = conn.cursor()
reminder_tasks = c.execute('SELECT * FROM tasks WHERE is_reminder = 1').fetchall()
conn.close()

if reminder_tasks:
    st.markdown("<h2 class='section-title'>🔔 Recordatorios</h2>", unsafe_allow_html=True)
    cols = st.columns(min(3, len(reminder_tasks)))
    
    for idx, task in enumerate(reminder_tasks):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="postit postit-reminder">
                <h4>{task[1]}</h4>
                <p>{task[2]}</p>
                <small>📅 {task[6]}</small>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"🗑️ Eliminar", key=f"reminder_{task[0]}", use_container_width=True):
                delete_task(task[0])
                st.success("✅ Tarea eliminada")
                st.rerun()

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #90a4ae;'>Creado con 🤍 para tu paz mental</p>", unsafe_allow_html=True)

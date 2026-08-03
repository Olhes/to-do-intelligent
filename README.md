# 🎋 Todo Inteligente - Lista de Tareas con IA

Una aplicación de lista de tareas inteligente que utiliza procesamiento de lenguaje natural para clasificar automáticamente tus tareas según urgencia, prioridad y categoría. Con una interfaz estética tipo post-its que transmite paz y calma.

## ✨ Características

- **🤖 Clasificación Automática con IA**: Usa GPT para analizar y clasificar tus tareas
- **🎯 Detección de Urgencia**: Identifica automáticamente tareas urgentes vs normales
- **📊 Categorización Inteligente**: Clasifica por Trabajo, Casa, Compras, Salud, Finanzas, etc.
- **🔔 Recordatorios**: Detecta recordatorios automáticamente
- **🗣️ Asistente Conversacional**: Un agente IA que te resume tus tareas con tono pacífico
- **🎨 Diseño Estético**: Interfaz tipo post-its con colores suaves y animaciones relajantes
- **📱 Secciones Dinámicas**: Las tareas se organizan según su urgencia automáticamente

## 🚀 Instalación

1. **Clona o navega al directorio del proyecto**:
   ```bash
   cd E:\Personal_proj\todo_list_inteligent
   ```

2. **Instala las dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configura tu API Key de OpenAI**:
   - Copia el archivo `.env.example` a `.env`:
     ```bash
     copy .env.example .env
     ```
   - Edita `.env` y agrega tu API key:
     ```
     OPENAI_API_KEY=sk-tu-api-key-aqui
     OPENAI_MODEL=gpt-3.5-turbo
     ```

## 🎮 Uso

1. **Inicia la aplicación**:
   ```bash
   streamlit run app.py
   ```

2. **La aplicación se abrirá en tu navegador** (generalmente en `http://localhost:8501`)

3. **Agrega una tarea**:
   - Escribe tu tarea en el panel lateral
   - Ejemplo: "Tengo que terminar el reporte de ventas antes de las 5pm o el jefe se va a enojar"
   - Haz clic en "🌟 Analizar y Agregar"
   - La IA analizará automáticamente la urgencia, prioridad y categoría

4. **Interactúa con tu asistente**:
   - Haz clic en "🗣️ Hablar con mi asistente"
   - El agente te dará un resumen pacífico de tus tareas pendientes

5. **Visualiza tus tareas**:
   - Las tareas urgentes aparecen en la sección 🔥 Urgente
   - Las tareas normales en 🌿 Normal
   - Los recordatorios en 🔔 Recordatorios

## 🎨 Cómo funciona la clasificación

La aplicación utiliza GPT para analizar:

- **Urgencia**: Detecta palabras como "hoy", "mañana", "urgente", "antes de", etc.
- **Prioridad**: Analiza el contexto y el tono del mensaje
- **Categoría**: Clasifica según el contenido (Trabajo, Casa, Compras, etc.)
- **Recordatorios**: Identifica si es un recordatorio o una tarea activa
- **Deadlines**: Extrae fechas y horas mencionadas

## 🏗️ Arquitectura

```
├── app.py              # Aplicación principal Streamlit
├── requirements.txt    # Dependencias de Python
├── .env.example       # Plantilla de configuración
├── .env               # Tu configuración (no commit)
└── tasks.db           # Base de datos SQLite (se crea automáticamente)
```

## 🧠 Tecnologías utilizadas

- **Streamlit**: Interfaz web interactiva
- **OpenAI GPT**: Procesamiento de lenguaje natural
- **SQLite**: Base de datos ligera
- **Python**: Lógica del backend

## 🌸 Diseño y UX

El diseño está pensado para transmitir paz y calma:

- **Colores suaves**: Gradientes en tonos pasteles
- **Animaciones suaves**: Transiciones fluidas
- **Tipografía clara**: Fácil de leer
- **Organización visual**: Secciones claras por urgencia
- **Feedback positivo**: Mensajes motivadores del asistente

## 📝 Ejemplos de uso

### Tarea Urgente
**Input**: "Tengo que terminar el reporte de ventas antes de las 5pm"
**Resultado**: Sección 🔥 Urgente, prioridad Alta, categoría Trabajo

### Tarea Normal
**Input**: "Comprar leche y pan mañana"
**Resultado**: Sección 🌿 Normal, prioridad Media, categoría Compras

### Recordatorio
**Input**: "Recordar llamar a mamá el domingo"
**Resultado**: Sección 🔔 Recordatorios, prioridad Baja

## 🔧 Personalización

Puedes personalizar:

1. **Colores**: Edita los estilos CSS en `app.py`
2. **Modelo de IA**: Cambia `OPENAI_MODEL` en `.env` (gpt-4, gpt-3.5-turbo, etc.)
3. **Categorías**: Modifica el prompt en `analyze_task_with_llm()`
4. **Tono del asistente**: Ajusta el prompt en `generate_summary()`

## 🐛 Solución de problemas

**Error de API Key**:
- Verifica que tu API key sea correcta en `.env`
- Asegúrate de tener créditos en OpenAI

**Error de dependencias**:
- Reinstala las dependencias: `pip install -r requirements.txt --upgrade`

**Base de datos corrupta**:
- Elimina `tasks.db` y reinicia la aplicación (se creará automáticamente)

## 📄 Licencia

Este proyecto es de uso personal. Siéntete libre de modificarlo y adaptarlo a tus necesidades.

## 🤝 Contribuciones

Este es un proyecto personal, pero las sugerencias son bienvenidas.

---

**Creado con 🤍 para tu paz mental**

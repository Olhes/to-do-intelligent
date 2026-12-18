# Arquitectura del Proyecto - Todo Inteligente

## Estructura Modular con MVC

El proyecto sigue una arquitectura modular donde cada dominio de negocio tiene su propia estructura MVC (Model-View-Controller) con rutas para conectar con el frontend.

```
todo_list_inteligent/
├── config/              # Configuración centralizada
│   ├── __init__.py
│   └── settings.py      # Variables de entorno y configuración
├── database/            # Capa de persistencia (compartida)
│   ├── __init__.py
│   ├── connection.py    # Gestión de conexión a SQLite
│   └── preferences_repository.py # Repositorio de preferencias de usuario
├── modules/             # Módulos de negocio con MVC completo
│   ├── __init__.py
│   ├── tasks/           # Módulo de gestión de tareas
│   │   ├── __init__.py
│   │   ├── model.py     # Modelo Task (dataclass)
│   │   ├── service.py   # Lógica de negocio de tareas
│   │   ├── controller.py # Controlador de tareas
│   │   └── routes.py    # Rutas/endpoints para Streamlit
│   ├── assistant/       # Módulo del asistente
│   │   ├── __init__.py
│   │   ├── model.py     # Modelos SummaryRequest/Response
│   │   ├── service.py   # Lógica del asistente (resúmenes) + TTSService (ElevenLabs)
│   │   ├── controller.py # Controlador del asistente
│   │   └── routes.py    # Rutas/endpoints para Streamlit
│   └── classification/  # Módulo de clasificación
│       ├── __init__.py
│       ├── model.py     # Modelos ClassificationRequest/Result
│       ├── service.py   # Lógica de clasificación (IA/reglas)
│       ├── controller.py # Controlador de clasificación
│       └── routes.py    # Rutas/endpoints para Streamlit
├── ui/                  # Componentes de interfaz de usuario
│   ├── __init__.py
│   ├── styles.py        # Estilos CSS
│   ├── sidebar_new.py   # Sidebar usando módulos
│   ├── task_display_new.py # Display usando módulos
│   └── assistant_new.py # Asistente usando módulos
├── app.py               # Orquestador principal (entry point)
├── requirements.txt     # Dependencias
└── .env                 # Variables de entorno (API keys)
```

## Patrón MVC por Módulo

Cada módulo en `modules/` sigue el patrón MVC:

### 1. Model (`model.py`)
- Define las estructuras de datos usando dataclasses
- Métodos para convertir a/desde diccionarios
- Ejemplo: `Task`, `SummaryRequest`, `ClassificationResult`

### 2. Service (`service.py`)
- Contiene la lógica de negocio del módulo
- Interactúa con la base de datos o servicios externos
- Es agnóstico a la capa de presentación
- Ejemplo: `TaskService`, `AssistantService`, `ClassificationService`

### 3. Controller (`controller.py`)
- Coordina entre el modelo y el servicio
- Maneja la lógica de orquestación
- Prepara datos para las rutas
- Ejemplo: `TaskController`, `AssistantController`, `ClassificationController`

### 4. Routes (`routes.py`)
- Define los "endpoints" para Streamlit
- Maneja la interacción con el usuario
- Conecta el controller con la UI
- Ejemplo: `TaskRoutes`, `AssistantRoutes`, `ClassificationRoutes`

## Módulos de Negocio

### 1. Tasks Module (`modules/tasks/`)
**Responsabilidad**: Gestión completa de tareas (CRUD)

- **Model**: `Task` (id, content, category, priority, urgency, is_reminder, created_at, deadline)
- **Service**: 
  - `create_task()`: Crear tarea en BD
  - `delete_task()`: Eliminar tarea
  - `get_all_tasks()`: Obtener todas
  - `get_tasks_by_urgency()`: Filtrar por urgencia
  - `get_reminders()`: Obtener recordatorios
- **Controller**: Orquesta las operaciones del service
- **Routes**: Expone endpoints para Streamlit (handle_create, handle_delete, etc.)

### 2. Assistant Module (`modules/assistant/`)
**Responsabilidad**: Generación de resúmenes conversacionales con audio

- **Model**: `SummaryRequest`, `SummaryResponse`
- **Service**:
  - `generate_summary()`: Genera resumen con Cohere o local
  - `TTSService` (clase interna): Text-to-Speech con ElevenLabs
    - `text_to_speech()`: Convierte texto a audio usando ElevenLabs
- **Controller**: Maneja solicitudes de resumen
- **Routes**: 
  - Renderiza UI del asistente (checkbox de permiso de audio)
  - Maneja preferencias persistentes de usuario
  - Genera audio automáticamente si el usuario lo permite

### 3. Classification Module (`modules/classification/`)
**Responsabilidad**: Clasificación inteligente de tareas

- **Model**: `ClassificationRequest`, `ClassificationResult`
- **Service**:
  - `classify_task()`: Clasifica usando Cohere o reglas locales
  - Detecta urgencia, prioridad, categoría, recordatorios
- **Controller**: Coordina la clasificación
- **Routes**: Renderiza formulario de entrada y maneja clasificación

## Flujo de Datos

### Creación de Tarea
```
Usuario → Sidebar (UI) → ClassificationRoutes → ClassificationController → ClassificationService
                                                      ↓
Usuario → Sidebar (UI) → TaskRoutes → TaskController → TaskService → BD
```

### Resumen de Tareas
```
Usuario → Assistant (UI) → AssistantRoutes → AssistantController → AssistantService
                                                              ↓
                                                    TaskService → BD
                                                              ↓
                                                    TTSService (ElevenLabs) → Audio
                                                              ↓
                                            PreferencesRepository → BD (preferencias)
```

## Base de Datos

### Tablas

1. **tasks**: Almacena todas las tareas del usuario
   - id, content, category, priority, urgency, is_reminder, created_at, deadline

2. **user_preferences**: Almacena preferencias persistentes del usuario
   - id, key (clave única), value, updated_at
   - Ejemplo: `audio_enabled = 'true'` para activar audio automático

## Ventajas de esta Arquitectura

- **Separación clara**: Cada módulo tiene su propio MVC
- **Independencia**: Los módulos pueden desarrollarse y probarse independientemente
- **Escalabilidad**: Fácil agregar nuevos módulos siguiendo el mismo patrón
- **Mantenibilidad**: Cambios en un módulo no afectan a otros
- **Testabilidad**: Cada capa puede probarse con mocks
- **Reutilización**: Los services pueden usarse en diferentes contextos (API web, CLI, etc.)
- **Flexibilidad**: Las rutas pueden adaptarse a diferentes frameworks (Streamlit, Flask, FastAPI)
- **Persistencia de preferencias**: Las configuraciones del usuario se guardan en BD
- **Modularidad de servicios**: TTSService está encapsulado dentro del módulo assistant

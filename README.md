# 🎋 Todo Inteligente - Lista de Tareas con IA

Una aplicación de lista de tareas inteligente que utiliza procesamiento de lenguaje natural para clasificar automáticamente tus tareas según urgencia, importancia y categoría. Con una interfaz moderna basada en la Matriz de Eisenhower, efectos visuales premium y arquitectura frontend-backend separada.

## ✨ Características

- **🤖 Clasificación Automática con IA**: Usa Cohere para analizar y clasificar tus tareas
- **🎯 Matriz de Eisenhower**: Organización visual en 4 cuadrantes (Urgente/Importante)
- **📊 Categorización Inteligente**: Clasifica por Trabajo, Casa, Compras, Salud, Finanzas, etc.
- **🔔 Recordatorios**: Detecta recordatorios automáticamente
- **🗣️ Asistente Conversacional**: Un agente IA que te resume tus tareas con tono pacífico
- **🔊 Text-to-Speech**: Escucha el resumen del asistente con ElevenLabs (voz natural)
- **💾 Preferencias Persistentes**: Tus configuraciones se guardan en la base de datos
- **🤖 Audio Automático**: El asistente te habla automáticamente al cargar si lo permites
- **🎨 Diseño Premium**: Interfaz con efectos de resina, animaciones suaves y texturas de pergamino
- **📱 Re-clasificación Manual**: Mueve tareas entre cuadrantes con un clic
- **🏗️ Arquitectura MVVM**: Código organizado en capas con patrón Model-View-ViewModel
- **🔐 Autenticación OAuth 2.0**: Login opcional con Google, GitHub o credenciales
- **🚀 Frontend Next.js**: Interfaz moderna con React, TypeScript y TailwindCSS
- **⚡ Backend FastAPI**: API RESTful con JWT para autenticación segura

## 🚀 Instalación

### Arquitectura del Proyecto

El proyecto ahora tiene una arquitectura separada:
- **Backend (Python)**: API FastAPI con autenticación JWT, clasificación IA y gestión de tareas
- **Frontend (Next.js)**: Interfaz React con TypeScript, TailwindCSS y autenticación OAuth 2.0

### Paso 1: Configurar el Backend

1. **Navega al directorio del proyecto**:
   ```bash
   cd E:\Personal_proj\todo_list_inteligent
   ```

2. **Instala las dependencias del backend**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configura tus variables de entorno**:
   - Copia el archivo `.env.example` a `.env`:
     ```bash
     copy .env.example .env
     ```
   - Edita `.env` y configura las siguientes variables:
     ```
     # API Keys
     COHERE_API_KEY=tu-api-key-aqui
     ELEVENLABS_API_KEY=tu-api-key-aqui

     # JWT Configuration
     JWT_SECRET_KEY=your-super-secret-jwt-key-change-this-in-production
     JWT_ALGORITHM=HS256
     JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30

     # OAuth Configuration (opcional, para validación backend)
     GOOGLE_CLIENT_ID=your-google-client-id
     GOOGLE_CLIENT_SECRET=your-google-client-secret
     GITHUB_CLIENT_ID=your-github-client-id
     GITHUB_CLIENT_SECRET=your-github-client-secret

     # API Server Configuration
     API_PORT=8000

     # Database Configuration
     DB_TYPE=sqlite
     DB_NAME=tasks.db
     ```

4. **Inicia el servidor FastAPI**:
   ```bash
   python api_server.py
   ```
   - El servidor estará disponible en: `http://localhost:8000`
   - API Docs disponibles en: `http://localhost:8000/docs`

### Paso 2: Configurar el Frontend

1. **Navega al directorio del frontend**:
   ```bash
   cd frontend
   ```

2. **Instala las dependencias con pnpm**:
   ```bash
   pnpm install
   ```

3. **Configura las variables de entorno del frontend**:
   - Crea el archivo `.env.local` en `frontend/`:
     ```
     # NextAuth Configuration
     NEXTAUTH_URL=http://localhost:3000
     NEXTAUTH_SECRET=your-super-secret-key-change-this-in-production

     # OAuth Providers
     GOOGLE_CLIENT_ID=your-google-client-id
     GOOGLE_CLIENT_SECRET=your-google-client-secret
     GITHUB_CLIENT_ID=your-github-client-id
     GITHUB_CLIENT_SECRET=your-github-client-secret

     # Backend API (FastAPI)
     NEXT_PUBLIC_API_URL=http://localhost:8000
     ```

4. **Inicia el servidor de desarrollo Next.js**:
   ```bash
   pnpm dev
   ```
   - El frontend estará disponible en: `http://localhost:3000`

### Paso 3: Configurar OAuth Providers (Opcional)

Para habilitar el login con Google y GitHub:

1. **Google OAuth**:
   - Ve a [Google Cloud Console](https://console.cloud.google.com)
   - Crea un proyecto y habilita Google+ API
   - Crea credenciales OAuth 2.0 (Client ID y Secret)
   - Agrega `http://localhost:3000/api/auth/callback/google` como Authorized Redirect URI
   - Copia las credenciales a los archivos `.env` y `frontend/.env.local`

2. **GitHub OAuth**:
   - Ve a [GitHub Developer Settings](https://github.com/settings/developers)
   - Crea una nueva OAuth App
   - Authorization callback URL: `http://localhost:3000/api/auth/callback/github`
   - Copia las credenciales a los archivos `.env` y `frontend/.env.local`

### Opción 4: Docker con PostgreSQL (Backend)

1. **Asegúrate de tener Docker y Docker Compose instalados**

2. **Configura las variables de entorno en `.env`**:
   ```
   DB_TYPE=postgresql
   DATABASE_NAME=DU_db
   DATABASE_USER=DU_user
   DATABASE_PASSWORD=tu_password_seguro
   POSTGRES_PORT=5434
   ```

3. **Inicia los contenedores**:
   ```bash
   docker-compose up -d
   ```

4. **Para detener los contenedores**:
   ```bash
   docker-compose down
   ```

## 🎮 Uso

### Frontend (Next.js)

1. **Accede a la aplicación**:
   - Frontend: `http://localhost:3000`
   - El login es opcional - puedes usar la aplicación sin autenticarte

2. **Autenticación (Opcional)**:
   - Haz clic en "Iniciar Sesión" en la esquina superior derecha
   - Elige entre:
     - **Google**: Login con tu cuenta de Google
     - **GitHub**: Login con tu cuenta de GitHub
     - **Credenciales**: Usa usuario/contraseña (demo: admin/admin)
   - Una vez autenticado, puedes cerrar sesión con el botón correspondiente

3. **Matriz de Eisenhower**:
   - Visualiza tus tareas organizadas en 4 cuadrantes
   - Cada cuadrante tiene animaciones de gradiente únicas
   - La rueda de control central permite acciones rápidas

### Backend (FastAPI)

1. **API Documentation**:
   - Accede a `http://localhost:8000/docs` para ver la documentación interactiva de Swagger UI
   - Prueba los endpoints directamente desde el navegador

2. **Endpoints de Autenticación**:
   - `POST /api/auth/login` - Login con credenciales (devuelve JWT)
   - `POST /api/auth/oauth` - Login con OAuth token
   - `GET /api/auth/verify` - Verificar token JWT



## 🎨 Cómo funciona la clasificación

La aplicación utiliza Cohere API (o reglas locales como fallback) para analizar:

- **Urgencia**: Detecta palabras como "hoy", "mañana", "urgente", "antes de", etc.
- **Importancia**: Analiza el impacto estratégico de la tarea (metas, objetivos, carrera, salud)
- **Prioridad**: Combina urgencia e importancia para determinar prioridad
- **Categoría**: Clasifica según el contenido (Trabajo, Casa, Compras, etc.)
- **Recordatorios**: Identifica si es un recordatorio o una tarea activa
- **Deadlines**: Extrae fechas y horas mencionadas

## 🏗️ Arquitectura

El proyecto sigue una arquitectura modular con separación frontend-backend:

```
todo_list_inteligent/
├── backend/              # Backend Python (FastAPI)
│   ├── config/          # Configuración centralizada
│   │   └── settings.py  # Variables de entorno y configuración
│   ├── database/        # Capa de persistencia
│   │   ├── connection.py # Gestión de conexión (SQLite/PostgreSQL)
│   │   └── preferences_repository.py # Repositorio de preferencias
│   ├── modules/         # Módulos de negocio con MVC
│   │   ├── tasks/       # Gestión de tareas (CRUD)
│   │   ├── assistant/    # Asistente conversacional
│   │   ├── classification/ # Clasificación de tareas
│   │   └── auth/        # Autenticación JWT
│   │       ├── service.py # Servicio JWT (crear/verificar tokens)
│   │       └── routes.py  # Endpoints de autenticación
│   ├── api_server.py    # Servidor FastAPI principal
│   ├── app.py           # Aplicación Streamlit (legacy)
│   ├── requirements.txt # Dependencias Python
│   └── .env.example     # Plantilla de configuración
│
├── frontend/            # Frontend Next.js
│   ├── app/             # App Router de Next.js
│   │   ├── api/auth/    # Rutas NextAuth
│   │   │   └── [...nextauth]/route.ts
│   │   ├── login/       # Página de login
│   │   ├── layout.tsx   # Layout principal
│   │   ├── page.tsx     # Página principal
│   │   └── globals.css  # Estilos globales
│   ├── components/      # Componentes reutilizables
│   │   ├── layout/      # Layout components
│   │   │   └── MainLayout.tsx
│   │   └── providers/   # Context providers
│   │       └── SessionProvider.tsx
│   ├── features/        # Features organizadas por dominio
│   │   └── eisenhower/  # Matriz de Eisenhower (MVVM)
│   │       ├── model/    # Modelos TypeScript
│   │       │   └── types.ts
│   │       ├── viewmodel/ # Lógica de estado
│   │       │   └── EisenhowerViewModel.ts
│   │       └── view/     # Componentes React
│   │           ├── EisenhowerMatrix.tsx
│   │           ├── QuadrantCard.tsx
│   │           ├── TaskNote.tsx
│   │           ├── ControlWheel.tsx
│   │           └── UserHeader.tsx
│   ├── package.json     # Dependencias npm
│   ├── tsconfig.json    # Configuración TypeScript
│   ├── tailwind.config.ts # Configuración TailwindCSS
│   ├── next.config.js   # Configuración Next.js
│   ├── middleware.ts    # Middleware de autenticación
│   ├── .env.local       # Variables de entorno (frontend)
│   └── README.md        # Documentación del frontend
│
└── README.md            # Documentación principal del proyecto
```

### Backend (Python/FastAPI)

**Módulos de Negocio:**
- **`modules/tasks/`**: Gestión de tareas con CRUD y clasificación por cuadrantes
- **`modules/assistant/`**: Asistente conversacional con TTS (ElevenLabs)
- **`modules/classification/`**: Clasificación IA usando Cohere o reglas locales
- **`modules/auth/`**: Autenticación JWT con OAuth 2.0

**Servidor API:**
- **`api_server.py`**: Servidor FastAPI con CORS configurado para Next.js
- Endpoints RESTful para autenticación y gestión de tareas
- Documentación automática con Swagger UI en `/docs`

### Frontend (Next.js/React)

**Arquitectura MVVM:**
- **Model**: `features/eisenhower/model/types.ts` - Interfaces TypeScript
- **ViewModel**: `features/eisenhower/viewmodel/EisenhowerViewModel.ts` - Estado y lógica
- **View**: `features/eisenhower/view/` - Componentes React

**Autenticación:**
- **NextAuth.js**: Gestión de sesiones con OAuth 2.0 (Google, GitHub)
- **Middleware**: Protección de rutas (opcional)
- **SessionProvider**: Context provider para toda la app

**Estilos:**
- **TailwindCSS**: Utility-first CSS framework
- **Animaciones personalizadas**: Gradientes animados, efectos de resina
- **Diseño responsive**: Adaptado a diferentes tamaños de pantalla

### Descripción de archivos de UI

**`ui/styles.py`**
- Estilos CSS globales de la aplicación
- Define el fondo general, estilos de botones, post-its legacy
- Compatible con componentes antiguos

**`ui/sidebar_new.py`**
- Componente del sidebar para entrada de tareas
- Formulario para agregar nuevas tareas
- Integración con módulo de clasificación

**`ui/assistant_new.py`**
- UI del asistente conversacional
- Muestra resumen de tareas generado por IA
- Controles para TTS (Text-to-Speech)

**`ui/eisenhower/__init__.py`**
- Exportaciones del paquete Eisenhower
- Facilita imports: `from ui.eisenhower import EisenhowerController`

**`ui/eisenhower/model.py`**
- **Quadrant**: Representa un cuadrante con título, color y tareas
- **EisenhowerMatrixModel**: Modelo principal con los 4 cuadrantes
- **TaskEditState**: Estado para edición de tareas (task_id, content, is_editing)
- **TaskMoveState**: Estado para mover tareas (task_id, current_quadrant, is_moving)

**`ui/eisenhower/view.py`**
- **EisenhowerView**: Responsable del renderizado HTML/CSS
- `render_styles()`: Retorna estilos CSS específicos
- `render_login_panel()`: Panel de usuario con avatar
- `render_quadrant()`: Renderiza un cuadrante con sus tareas
- `render_control_wheel()`: Rueda de control central animada
- `render_move_modal()`: Modal para re-clasificar tareas
- `render_edit_modal()`: Modal para editar contenido

**`ui/eisenhower/viewmodel.py`**
- **EisenhowerViewModel**: Lógica de estado y coordinación
- `load_data()`: Carga tareas desde TaskRoutes
- `start_edit()`, `save_edit()`, `cancel_edit()`: Gestión de edición
- `start_move()`, `execute_move()`, `cancel_move()`: Gestión de movimiento
- `save_to_session()`, `load_from_session()`: Persistencia en Streamlit session_state

**`ui/eisenhower/controller.py`**
- **EisenhowerController**: Orquesta la interacción entre capas
- `render()`: Renderiza la matriz completa
- `_render_quadrants_grid()`: Organiza cuadrantes en grid 2x2
- `_render_task_buttons()`: Botones Mover/Editar para cada tarea
- `_render_modals()`: Renderiza modales de edición y movimiento

**`ui/eisenhower/styles.py`**
- Estilos CSS específicos para la matriz de Eisenhower
- Efectos de resina brillante en cuadrantes
- Animaciones de flotación en tarjetas
- Rotación y pulsación de la rueda de control
- Texturas de pergamino para tareas

## 🧠 Tecnologías utilizadas

### Backend (Python)
- **FastAPI**: Framework API moderno y rápido
- **Streamlit**: Interfaz web interactiva (legacy)
- **Cohere**: Procesamiento de lenguaje natural (opcional)
- **ElevenLabs**: Text-to-Speech con voz natural (opcional)
- **PyJWT**: Autenticación con tokens JWT
- **bcrypt**: Hashing de contraseñas
- **SQLite**: Base de datos ligera (local)
- **PostgreSQL**: Base de datos relacional (Docker)
- **Docker**: Contenedorización
- **Python**: Lógica del backend

### Frontend (Next.js)
- **Next.js 14**: Framework React con App Router
- **React 18**: Biblioteca UI
- **TypeScript**: Tipado estático
- **TailwindCSS**: Framework CSS utility-first
- **NextAuth.js**: Autenticación con OAuth 2.0
- **Lucide React**: Iconos modernos
- **pnpm**: Gestor de paquetes eficiente

## 🌸 Diseño y UX

El diseño está pensado para transmitir paz y calma:

- **Colores suaves**: Gradientes en tonos pasteles
- **Animaciones suaves**: Transiciones fluidas
- **Tipografía clara**: Fácil de leer
- **Organización visual**: Secciones claras por urgencia
- **Feedback positivo**: Mensajes motivadores del asistente

## 📝 Ejemplos de uso

### Tarea Urgente e Importante (Cuadrante Rojo)
**Input**: "Tengo que terminar el reporte de ventas antes de las 5pm o el jefe se va a enojar"
**Resultado**: � Urgente e Importante, prioridad Alta, categoría Trabajo

### Tarea Importante, No Urgente (Cuadrante Azul)
**Input**: "Estudiar para el examen de certificación la próxima semana"
**Resultado**: 🔵 Importante, No Urgente, prioridad Media, categoría Estudio

### Tarea Urgente, No Importante (Cuadrante Verde)
**Input**: "Responder correos no importantes hoy"
**Resultado**: 🟢 Urgente, No Importante, prioridad Media, categoría Trabajo

### Tarea Ni Urgente ni Importante (Cuadrante Amarillo)
**Input**: "Ver series este fin de semana"
**Resultado**: 🟡 Ni Urgente ni Importante, prioridad Baja, categoría Ocio

## 🔧 Personalización

Puedes personalizar:

1. **Colores**: Edita los estilos CSS en `ui/styles.py`
2. **Modelo de IA**: Cambia `COHERE_MODEL` en `config/settings.py`
3. **Categorías**: Modifica el prompt en `modules/classification/service.py`
4. **Tono del asistente**: Ajusta el prompt en `modules/assistant/service.py`

## 🐛 Solución de problemas

**Error de API Key**:
- Verifica que tu API key sea correcta en `.env`
- Asegúrate de tener créditos en Cohere
- Si no tienes API key, el sistema usará reglas locales automáticamente

**Error de dependencias**:
- Reinstala las dependencias: `pip install -r requirements.txt --upgrade`

**Base de datos corrupta**:
- Elimina `tasks.db` y reinicia la aplicación (se creará automáticamente)

**Audio no se reproduce**:
- Verifica que `ELEVENLABS_API_KEY` esté configurada en `.env`
- Asegúrate de tener conexión a internet (ElevenLabs requiere conexión)
- Los navegadores pueden bloquear el autoplay; usa el botón "🔊 Reproducir resumen" si es necesario
- Marca el checkbox de permiso de audio para activar la reproducción automática

## 📄 Licencia

Este proyecto es de uso personal. Siéntete libre de modificarlo y adaptarlo a tus necesidades.

## 🤝 Contribuciones

Este es un proyecto personal, pero las sugerencias son bienvenidas.

---

**Creado con 🤍 para tu paz mental**

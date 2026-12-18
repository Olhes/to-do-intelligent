# Frontend Next.js - Todo Inteligente

Frontend de la aplicación Todo Inteligente construido con Next.js 14, TypeScript, TailwindCSS y autenticación OAuth 2.0.

## Arquitectura por Capas (MVVM)

El proyecto sigue una arquitectura por capas para mantener el código organizado y mantenible:

```
frontend/
├── app/                    # Next.js App Router
│   ├── api/auth/           # Rutas NextAuth
│   │   └── [...nextauth]/  # Configuración OAuth 2.0
│   ├── login/              # Página de login
│   ├── layout.tsx          # Layout principal con SessionProvider
│   ├── page.tsx            # Página principal
│   ├── globals.css         # Estilos globales y animaciones
│   └── middleware.ts       # Middleware de autenticación
├── components/             # Componentes reutilizables
│   ├── layout/
│   │   └── MainLayout.tsx  # Layout principal
│   └── providers/
│       └── SessionProvider.tsx  # Context provider de NextAuth
├── features/               # Features con arquitectura MVVM
│   └── eisenhower/         # Matriz de Eisenhower
│       ├── model/          # Capa de Modelo
│       │   └── types.ts    # Interfaces TypeScript
│       ├── viewmodel/      # Capa de ViewModel
│       │   └── EisenhowerViewModel.ts
│       └── view/           # Capa de Vista
│           ├── EisenhowerMatrix.tsx
│           ├── QuadrantCard.tsx
│           ├── TaskNote.tsx
│           ├── ControlWheel.tsx
│           └── UserHeader.tsx
├── package.json           # Dependencias (pnpm)
├── tsconfig.json          # Configuración TypeScript
├── tailwind.config.ts     # Configuración TailwindCSS con animaciones
├── next.config.js         # Configuración Next.js
├── .env.local             # Variables de entorno (no versionar)
└── README.md              # Esta documentación
```

## Instalación

1. **Navegar al directorio del frontend**:
   ```bash
   cd frontend
   ```

2. **Instalar dependencias** (usando pnpm):
   ```bash
   pnpm install
   ```

3. **Configurar variables de entorno**:
   - Crea el archivo `.env.local` en el directorio `frontend/`
   - Agrega las siguientes variables:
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

4. **Iniciar el servidor de desarrollo**:
   ```bash
   pnpm dev
   ```

5. **Abrir en el navegador**:
   ```
   http://localhost:3000
   ```

## Características

- **Matriz de Eisenhower**: Visualización de tareas en 4 cuadrantes con animaciones de gradiente
- **Arquitectura MVVM**: Separación clara entre Modelo, Vista y ViewModel
- **Autenticación OAuth 2.0**: Login opcional con Google, GitHub o credenciales
- **NextAuth.js**: Gestión de sesiones segura con JWT
- **Estilos Avanzados**: Efectos de resina, texturas de pergamino, animaciones personalizadas
- **TypeScript**: Tipado estático para mayor seguridad
- **TailwindCSS**: Estilos utility-first con animaciones custom
- **Responsive**: Diseño adaptable a diferentes tamaños de pantalla
- **Login Opcional**: La aplicación es accesible sin autenticación

## Autenticación

### Proveedores OAuth

El frontend soporta login con:
- **Google**: OAuth 2.0 con Google Cloud Console
- **GitHub**: OAuth 2.0 con GitHub Developer Settings
- **Credenciales**: Usuario/contraseña (demo: admin/admin)

### Configuración de OAuth

1. **Google OAuth**:
   - Ve a [Google Cloud Console](https://console.cloud.google.com)
   - Crea un proyecto y habilita Google+ API
   - Crea credenciales OAuth 2.0
   - Agrega `http://localhost:3000/api/auth/callback/google` como Authorized Redirect URI

2. **GitHub OAuth**:
   - Ve a [GitHub Developer Settings](https://github.com/settings/developers)
   - Crea una nueva OAuth App
   - Authorization callback URL: `http://localhost:3000/api/auth/callback/github`

### Middleware

El middleware (`middleware.ts`) protege rutas bajo `/protected/*`. La página principal es pública y el login es opcional.

## Conexión con Backend

El frontend se conecta con el backend FastAPI a través de la variable de entorno `NEXT_PUBLIC_API_URL`.

**Endpoints de autenticación disponibles:**
- `POST /api/auth/login` - Login con credenciales
- `POST /api/auth/oauth` - Login con OAuth token
- `GET /api/auth/verify` - Verificar token JWT

## Scripts Disponibles

- `pnpm dev` - Inicia servidor de desarrollo
- `pnpm build` - Construye para producción
- `pnpm start` - Inicia servidor de producción
- `pnpm lint` - Ejecuta linter

## Tecnologías

- **Next.js 14**: Framework React con App Router
- **React 18**: Biblioteca UI
- **TypeScript**: Tipado estático
- **TailwindCSS**: Framework CSS utility-first
- **NextAuth.js**: Autenticación con OAuth 2.0
- **Lucide React**: Iconos modernos
- **pnpm**: Gestor de paquetes eficiente

## Notas de Desarrollo

- Las dependencias se instalan una sola vez con `pnpm install`
- Los cambios en `.env.local` requieren reiniciar el servidor
- La autenticación es opcional - la app funciona sin login
- Los componentes usan named exports para mejor consistencia

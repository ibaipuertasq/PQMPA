# PQMPA - Chat Application with Claude AI

> **MVP Sprint 1** - Full-stack chat application powered by Claude Haiku 3.5

![Status](https://img.shields.io/badge/status-MVP-green)
![Docker](https://img.shields.io/badge/docker-ready-blue)
![Backend](https://img.shields.io/badge/backend-FastAPI-009688)
![Frontend](https://img.shields.io/badge/frontend-React-61dafb)

---

## 📋 Tabla de Contenidos

- [Descripción](#-descripción)
- [Stack Tecnológico](#-stack-tecnológico)
- [Arquitectura](#-arquitectura)
- [Funcionalidades MVP](#-funcionalidades-mvp)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [APIs y Endpoints](#-apis-y-endpoints)
- [Configuración y Despliegue](#-configuración-y-despliegue)
- [Logging y Monitoreo](#-logging-y-monitoreo)
- [Desarrollo](#-desarrollo)
- [Roadmap](#-roadmap)

---

## 🎯 Descripción

PQMPA es una aplicación de chat moderna que utiliza Claude Haiku 3.5 de Anthropic como motor de inteligencia artificial. El proyecto está diseñado con una arquitectura full-stack moderna, completamente contenedorizada con Docker para facilitar el desarrollo y despliegue.

### ✨ Características Principales

- 💬 **Chat en tiempo real** con Claude Haiku 3.5
- 🔒 **Seguridad mejorada** con usuarios no-root en contenedores
- 📊 **Logging avanzado** con seguimiento de requests y métricas
- 🐳 **Docker-first** con multi-stage builds optimizados
- 🎨 **UI moderna** con React y Tailwind CSS
- ⚡ **Performance** con caching y compresión gzip
- 🏥 **Health checks** automáticos

---

## 🛠 Stack Tecnológico

### Backend

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **Python** | 3.12 | Lenguaje base |
| **FastAPI** | 0.115+ | Framework web asíncrono |
| **Pydantic AI** | 0.0.14+ | Integración con modelos AI |
| **Anthropic SDK** | 0.39+ | Cliente de Claude API |
| **Uvicorn** | 0.32+ | Servidor ASGI |
| **Loguru** | 0.7+ | Logging estructurado |
| **Pydantic Settings** | 2.6+ | Gestión de configuración |

### Frontend

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **React** | 19.1+ | Librería UI |
| **TypeScript** | 5.9+ | Type safety |
| **Vite** | 7.2+ | Build tool y dev server |
| **Tailwind CSS** | 4.1+ | Estilos utility-first |
| **Lucide React** | 0.553+ | Iconos |

### Infraestructura

| Tecnología | Propósito |
|------------|-----------|
| **Docker** | Contenedorización |
| **Docker Compose** | Orquestación multi-container |
| **Nginx** | Servidor web para frontend |
| **Alpine Linux** | Imagen base ligera |

---

## 🏗 Arquitectura

### Diagrama de Componentes

```
┌─────────────────────────────────────────────────────────────┐
│                         Docker Network                       │
│  ┌──────────────────┐              ┌──────────────────┐    │
│  │   Frontend       │              │    Backend       │    │
│  │   (Nginx)        │──────────────│   (FastAPI)      │    │
│  │   Port: 3000     │   HTTP/API   │   Port: 8000     │    │
│  │                  │              │                  │    │
│  │  React + Vite    │              │  Pydantic AI     │    │
│  │  Tailwind CSS    │              │  + Claude API    │    │
│  └──────────────────┘              └──────────────────┘    │
│           │                                 │               │
│           │                                 │               │
│           ▼                                 ▼               │
│    Static Assets                    Persistent Logs        │
│    (Gzip + Cache)                   (/app/logs)            │
└─────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
                            Anthropic Claude API
                            (Claude Haiku 3.5)
```

### Flujo de Datos

1. **Usuario** → Escribe mensaje en la UI de React
2. **Frontend** → Envía POST request a `/api/chat`
3. **Vite Proxy** → Reescribe `/api/*` → `http://backend:8000/*`
4. **Logging Middleware** → Registra request con ID único
5. **Chat Endpoint** → Valida y procesa el mensaje
6. **Pydantic AI Agent** → Ejecuta llamada a Claude API
7. **Claude Haiku** → Genera respuesta
8. **Response** → Devuelve JSON con respuesta y metadata
9. **Frontend** → Renderiza respuesta en el chat

---

## ⚡ Funcionalidades MVP

### ✅ Implementado en Sprint 1

#### Backend
- [x] API REST con FastAPI
- [x] Integración con Claude Haiku 3.5 via Pydantic AI
- [x] Sistema de logging estructurado con Loguru
- [x] Middleware de logging para todas las requests HTTP
- [x] Health checks automáticos
- [x] Gestión de configuración con variables de entorno
- [x] Manejo robusto de errores
- [x] CORS configurado
- [x] Documentación automática con OpenAPI/Swagger

#### Frontend
- [x] Interfaz de chat moderna con React
- [x] Componentes reutilizables con TypeScript
- [x] Estilos con Tailwind CSS v4
- [x] Manejo de estado del chat
- [x] Indicadores de carga
- [x] Manejo de errores en UI

#### DevOps
- [x] Dockerfiles multi-stage optimizados
- [x] Docker Compose para orquestación
- [x] Health checks en ambos servicios
- [x] Network privada entre servicios
- [x] Volúmenes persistentes para logs
- [x] Configuración de Nginx con gzip y caching
- [x] Security headers

---

## 📁 Estructura del Proyecto

```
PQMPA/
├── backend/                      # Backend Python/FastAPI
│   ├── src/
│   │   ├── agents/              # Agentes de Pydantic AI
│   │   │   ├── __init__.py
│   │   │   └── base_agent.py    # Agente principal de Claude
│   │   ├── api/                 # Endpoints de API
│   │   │   ├── __init__.py
│   │   │   └── chat.py          # Endpoint de chat
│   │   ├── core/                # Configuración central
│   │   │   ├── __init__.py
│   │   │   ├── config.py        # Settings con Pydantic
│   │   │   └── logging_config.py # Configuración de logs
│   │   ├── middleware/          # Middlewares personalizados
│   │   │   ├── __init__.py
│   │   │   └── logging.py       # Middleware de logging HTTP
│   │   ├── models/              # Modelos Pydantic
│   │   │   ├── __init__.py
│   │   │   └── chat.py          # Request/Response models
│   │   ├── tools/               # Tools para Pydantic AI
│   │   │   ├── __init__.py
│   │   │   └── time_tools.py    # Herramienta de tiempo
│   │   └── main.py              # Aplicación FastAPI principal
│   ├── logs/                    # Logs persistentes (montado como volumen)
│   ├── .env                     # Variables de entorno
│   ├── .dockerignore
│   ├── Dockerfile               # Multi-stage build
│   ├── requirements.txt         # Dependencias Python
│   ├── pyproject.toml           # Configuración Poetry
│   └── run.py                   # Script de inicio
│
├── frontend/                    # Frontend React/TypeScript
│   ├── src/
│   │   ├── components/          # Componentes React
│   │   │   ├── chat/
│   │   │   │   ├── ChatContainer.tsx
│   │   │   │   ├── ChatInput.tsx
│   │   │   │   └── ChatMessage.tsx
│   │   │   └── ui/              # Componentes UI base
│   │   ├── lib/
│   │   │   ├── api.ts           # Cliente API
│   │   │   └── utils.ts         # Utilidades
│   │   ├── types/
│   │   │   └── chat.ts          # Tipos TypeScript
│   │   ├── App.tsx              # Componente principal
│   │   ├── main.tsx             # Entry point
│   │   └── index.css            # Estilos globales
│   ├── public/                  # Assets estáticos
│   ├── .dockerignore
│   ├── Dockerfile               # Multi-stage build
│   ├── nginx.conf               # Configuración Nginx
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   └── tailwind.config.js
│
├── docker-compose.yml           # Orquestación de servicios
├── DOCKER.md                    # Documentación Docker
└── README.md                    # Este archivo
```

---

## 🔌 APIs y Endpoints

### Base URL

- **Desarrollo local**: `http://localhost:8000`
- **Docker**: `http://localhost:8000`

### Endpoints

#### 1. Health Check - Root

```http
GET /
```

**Respuesta:**
```json
{
  "message": "PQMPA Backend API",
  "version": "0.1.0",
  "docs": "/docs",
  "health": "/health"
}
```

---

#### 2. Health Check - General

```http
GET /health
```

**Descripción:** Verifica que la aplicación esté corriendo.

**Respuesta:**
```json
{
  "status": "healthy",
  "environment": "development",
  "version": "0.1.0"
}
```

---

#### 3. Chat Endpoint

```http
POST /chat
```

**Descripción:** Envía un mensaje al agente de Claude y recibe una respuesta.

**Headers:**
```
Content-Type: application/json
```

**Body:**
```json
{
  "message": "Hello, how are you?"
}
```

**Validaciones:**
- `message`: string, requerido, 1-10000 caracteres
- No puede estar vacío (sin espacios)

**Respuesta Exitosa (200):**
```json
{
  "response": "Hello! I'm doing well, thank you for asking. How can I help you today?",
  "metadata": {
    "model": "claude-3-5-haiku-20241022",
    "timestamp": "2025-11-08T09:30:04.069469",
    "duration_seconds": 1.750077,
    "message_length": 18,
    "response_length": 76,
    "usage": {
      "input_tokens": null,
      "output_tokens": null,
      "total_tokens": null
    }
  }
}
```

**Respuesta de Error (400):**
```json
{
  "detail": "Message cannot be empty"
}
```

**Respuesta de Error (500):**
```json
{
  "detail": "Failed to process message: [error details]"
}
```

**Ejemplo con cURL:**
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the current time?"}'
```

---

#### 4. Chat Service Health

```http
GET /chat/health
```

**Descripción:** Verifica que el servicio de chat esté operacional.

**Respuesta:**
```json
{
  "status": "healthy",
  "service": "chat"
}
```

---

### Documentación Interactiva

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

---

## ⚙️ Configuración y Despliegue

### Variables de Entorno

Crear archivo `backend/.env`:

```env
# Anthropic API Configuration
ANTHROPIC_API_KEY=sk-ant-api03-xxxxxxxxxxxxx

# Application Environment
ENVIRONMENT=development          # development | production
LOG_LEVEL=INFO                  # DEBUG | INFO | WARNING | ERROR

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000

# CORS Configuration
ALLOWED_ORIGINS=["http://localhost:3000","http://localhost:5173"]
```

### Despliegue con Docker (Recomendado)

```bash
# 1. Clonar el repositorio
git clone <repository-url>
cd PQMPA

# 2. Configurar variables de entorno
cp backend/.env.example backend/.env
# Editar backend/.env y añadir tu ANTHROPIC_API_KEY

# 3. Levantar con Docker Compose
docker compose up -d

# 4. Ver logs
docker compose logs -f

# 5. Acceder a la aplicación
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Comandos Docker Útiles

```bash
# Ver estado de los servicios
docker compose ps

# Ver logs de un servicio específico
docker compose logs -f backend
docker compose logs -f frontend

# Reiniciar un servicio
docker compose restart backend

# Reconstruir imágenes
docker compose build --no-cache

# Parar todos los servicios
docker compose down

# Parar y eliminar volúmenes
docker compose down -v
```

### Despliegue Local (Sin Docker)

#### Backend

```bash
cd backend

# Instalar dependencias (con Poetry)
poetry install

# O con pip
pip install -r requirements.txt

# Configurar .env
cp .env.example .env
# Editar .env con tu API key

# Ejecutar
python run.py
```

#### Frontend

```bash
cd frontend

# Instalar dependencias
npm install

# Ejecutar en desarrollo
npm run dev

# Build para producción
npm run build
```

---

## 📊 Logging y Monitoreo

### Sistema de Logging

El proyecto implementa un sistema de logging avanzado con **Loguru**:

#### Características

- **Formato JSON** en producción para procesamiento automático
- **Formato legible con colores** en desarrollo
- **Rotación automática** por tamaño (10 MB)
- **Retención** de 30 días
- **Compresión ZIP** de logs antiguos
- **Request tracking** con IDs únicos

#### Niveles de Log

```python
DEBUG    # Información detallada para debugging
INFO     # Eventos generales (default)
WARNING  # Advertencias, comportamiento inesperado
ERROR    # Errores que permiten continuar
```

#### Ubicación de Logs

```
backend/logs/
├── app_2025-11-08.log         # Log del día actual
├── app_2025-11-07.log.zip     # Logs comprimidos
└── app_2025-11-06.log.zip
```

#### Ejemplo de Logs

**Desarrollo:**
```
2025-11-08 09:30:04.069 | INFO     | middleware.logging:dispatch:40 | >> POST /chat | Client: 127.0.0.1 | User-Agent: curl/7.85.0
2025-11-08 09:30:04.069 | INFO     | api.chat:chat:48 | [140a2299] Chat request received | Message length: 18 chars | Preview: Hello, how are you?...
2025-11-08 09:30:04.069 | INFO     | agents.base_agent:run_agent:81 | Running agent with message: Hello, how are you?...
2025-11-08 09:30:05.819 | INFO     | agents.base_agent:run_agent:112 | Agent response completed in 1.75s | Input: 18 chars | Output: 76 chars
2025-11-08 09:30:05.819 | INFO     | api.chat:chat:68 | [140a2299] Chat request completed | Response time: 1.75s | Response length: 76 chars
2025-11-08 09:30:05.821 | INFO     | middleware.logging:dispatch:57 | << POST /chat | Status: 200 | Time: 1.752s | Size: 462 bytes
```

**Producción (JSON):**
```json
{"time": "2025-11-08 09:30:04.069", "level": "INFO", "message": "[140a2299] Chat request received | Message length: 18 chars", "module": "chat", "function": "chat", "line": 48}
```

#### Métricas Registradas

- **Request ID único** para tracking
- **Tiempo de respuesta** en cada capa
- **Tamaño de mensaje** y respuesta
- **IP del cliente** y User-Agent
- **Códigos de estado HTTP**
- **Duración de procesamiento** del agente
- **Errores con traceback completo**

---

## 👨‍💻 Desarrollo

### Arquitectura de Componentes

#### Backend - Pydantic AI Agent

```python
# agents/base_agent.py
- get_agent(): Inicializa agente Claude (singleton)
- run_agent(message): Procesa mensaje y devuelve respuesta
```

**Features:**
- Lazy initialization del agente
- System prompt configurable
- Herramientas extensibles (tools)
- Logging detallado de cada operación

#### Backend - Middleware

```python
# middleware/logging.py
- LoggingMiddleware: Registra todas las HTTP requests
  - Request: método, path, cliente, user-agent
  - Response: status, tiempo, tamaño
  - Headers personalizados: X-Process-Time
```

#### Frontend - Componentes

```typescript
// ChatContainer.tsx
- Gestiona estado del chat
- Lista de mensajes
- Auto-scroll

// ChatInput.tsx
- Input de usuario
- Submit con Enter
- Indicador de loading

// ChatMessage.tsx
- Renderizado de mensaje individual
- Diferencia usuario/asistente
- Timestamp
```

### Testing

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm run test
```

### Code Quality

```bash
# Backend - Linting
ruff check .

# Backend - Formatting
black .

# Frontend - Linting
npm run lint
```

---

## 🚀 Roadmap

### Sprint 2 (Próximo)
- [ ] Autenticación de usuarios
- [ ] Historial de conversaciones persistente
- [ ] Soporte para múltiples modelos de Claude
- [ ] Streaming de respuestas
- [ ] Rate limiting

### Sprint 3
- [ ] Base de datos (PostgreSQL)
- [ ] WebSockets para chat en tiempo real
- [ ] Compartir conversaciones
- [ ] Temas (dark/light mode)
- [ ] Internacionalización (i18n)

### Sprint 4
- [ ] Deployment a producción (AWS/GCP)
- [ ] CI/CD con GitHub Actions
- [ ] Monitoring con Prometheus/Grafana
- [ ] Backups automáticos
- [ ] CDN para assets estáticos

---

## 📝 Notas Técnicas

### Decisiones de Arquitectura

1. **FastAPI vs Flask**: Elegido FastAPI por async nativo, validación automática con Pydantic, y documentación OpenAPI incluida.

2. **Pydantic AI vs LangChain**: Pydantic AI ofrece mejor integración con FastAPI, type safety superior, y menos overhead.

3. **Docker multi-stage builds**: Reduce tamaño de imágenes en ~80% (Backend: 200MB vs 1GB, Frontend: 50MB vs 500MB).

4. **Nginx en producción**: Mejor performance para servir assets estáticos comparado con Node.js.

5. **Loguru vs logging nativo**: Mejor API, colores automáticos, rotación incluida, y formato JSON para producción.

### Limitaciones Conocidas

- **No persistencia**: Los mensajes se pierden al recargar (se resolverá en Sprint 2)
- **Un modelo**: Solo Claude Haiku (se añadirán más opciones)
- **No streaming**: Respuestas completas (streaming en Sprint 2)
- **Sin autenticación**: API abierta (autenticación en Sprint 2)

---

## 📄 Licencia

Este proyecto es parte de un MVP de desarrollo.

---

## 🤝 Contribuciones

MVP en desarrollo activo. Roadmap disponible arriba.

---

## 📞 Soporte

- **Documentación**: Ver [DOCKER.md](DOCKER.md) para detalles de Docker
- **Issues**: Reportar problemas en el repositorio
- **API Docs**: http://localhost:8000/docs cuando el servidor esté corriendo

---

**Última actualización**: Sprint 1 MVP - Noviembre 2025

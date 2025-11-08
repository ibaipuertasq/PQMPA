# Quick Start Guide

## Problema Resuelto: Errores de Importación

Los errores de importación que experimentabas se debían a:

1. **Falta de paquetes instalados** - Los paquetes ahora están instalados correctamente
2. **API key requerida** - Agregamos un valor por defecto temporal
3. **Inicialización del agente** - Implementamos lazy loading para evitar errores al importar

## Instalación Completada

Todos los paquetes necesarios ya están instalados:
- ✅ FastAPI
- ✅ Uvicorn
- ✅ Pydantic AI
- ✅ Pydantic Settings
- ✅ Python Dotenv
- ✅ Loguru
- ✅ Anthropic

## Configuración

1. **Edita el archivo `.env`** (ya existe en `backend/.env`):
   ```env
   ANTHROPIC_API_KEY=tu-clave-api-real-aqui
   ENVIRONMENT=development
   LOG_LEVEL=INFO
   ```

2. Reemplaza `tu-clave-api-real-aqui` con tu API key real de Anthropic

## Ejecutar el Servidor

### Opción 1: Usando el script run.py (Recomendado)
```bash
cd backend
python run.py
```

### Opción 2: Usando uvicorn directamente
```bash
cd backend/src
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Opción 3: Ejecutar main.py
```bash
cd backend/src
python main.py
```

## Probar la API

Una vez que el servidor esté corriendo, visita:

- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Chat Health**: http://localhost:8000/chat/health

## Ejemplo de uso con curl

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "What time is it?"}'
```

## Ejemplo con Python

```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={"message": "Hello! What time is it?"}
)

print(response.json())
```

## Verificar que todo funciona

```bash
# Test imports
cd backend/src
python -c "from main import app; print('Imports OK')"

# Test config
python -c "from core.config import settings; print(f'Environment: {settings.environment}')"
```

## Solución de Problemas

### Error: "Module not found"
- Asegúrate de estar en el directorio `backend/src` cuando ejecutes
- O usa el script `run.py` desde `backend/`

### Error: "ANTHROPIC_API_KEY required"
- Edita `backend/.env` y agrega tu API key real
- O configura la variable de entorno: `set ANTHROPIC_API_KEY=tu-clave`

### Error: "Port already in use"
- Cambia el puerto en `.env`: `API_PORT=8001`
- O especifica otro puerto: `python run.py --port 8001`

## Estructura del Proyecto

```
backend/
├── src/               # Código fuente
│   ├── agents/       # Agentes AI
│   ├── api/          # Endpoints
│   ├── core/         # Configuración
│   ├── models/       # Modelos Pydantic
│   ├── tools/        # Herramientas del agente
│   └── main.py       # App principal
├── tests/            # Tests
├── .env              # Variables de entorno (configurar aquí)
├── .env.example      # Template
├── run.py            # Script de inicio
└── README.md         # Documentación completa
```

## Siguiente Paso

Edita `backend/.env` y agrega tu API key de Anthropic para poder usar el agente AI.

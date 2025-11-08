# Docker Setup - PQMPA

Instrucciones para ejecutar la aplicación PQMPA usando Docker y Docker Compose.

## Requisitos Previos

- [Docker](https://docs.docker.com/get-docker/) instalado (versión 20.10 o superior)
- [Docker Compose](https://docs.docker.com/compose/install/) instalado (versión 2.0 o superior)

## Configuración Inicial

1. **Configurar variables de entorno**

   Asegúrate de tener tu API key de Anthropic configurada en `backend/.env`:

   ```bash
   ANTHROPIC_API_KEY=tu-api-key-aqui
   ENVIRONMENT=development
   LOG_LEVEL=INFO
   ```

## Comandos Docker

### Construcción y Ejecución

```bash
# Construir y levantar todos los servicios
docker-compose up --build

# Levantar en modo detached (background)
docker-compose up -d

# Ver logs
docker-compose logs -f

# Ver logs de un servicio específico
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Parar y Limpiar

```bash
# Parar los servicios
docker-compose down

# Parar y eliminar volúmenes
docker-compose down -v

# Parar y eliminar imágenes también
docker-compose down --rmi all
```

### Reconstruir Servicios

```bash
# Reconstruir todo
docker-compose build

# Reconstruir sin cache
docker-compose build --no-cache

# Reconstruir un servicio específico
docker-compose build backend
docker-compose build frontend
```

## Acceso a la Aplicación

Una vez que los contenedores estén corriendo:

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Backend Docs**: http://localhost:8000/docs
- **Health Check Backend**: http://localhost:8000/health
- **Health Check Frontend**: http://localhost:3000/health

## Estructura de Servicios

### Backend (FastAPI + Python)
- **Puerto**: 8000
- **Imagen base**: Python 3.12-slim
- **Usuario**: appuser (no-root)
- **Health check**: GET /health cada 30s
- **Logs**: Montados en `./backend/logs`

### Frontend (React + Vite + Nginx)
- **Puerto**: 3000
- **Imagen base**: Node 20 (build) + Nginx Alpine (runtime)
- **Usuario**: appuser (no-root)
- **Health check**: wget cada 30s
- **Optimizaciones**: Compresión gzip, caching de assets

## Desarrollo con Docker

### Hot-reload en Backend (opcional)

Para habilitar hot-reload en el backend, descomenta la siguiente línea en `docker-compose.yml`:

```yaml
volumes:
  - ./backend/src:/app/src:ro
```

### Ejecutar comandos dentro de los contenedores

```bash
# Shell en el backend
docker-compose exec backend sh

# Shell en el frontend
docker-compose exec frontend sh

# Ejecutar pytest en el backend
docker-compose exec backend pytest

# Ver variables de entorno del backend
docker-compose exec backend env
```

## Troubleshooting

### El backend no puede conectarse a la API de Anthropic

1. Verifica que tu API key esté correctamente configurada en `backend/.env`
2. Verifica que el contenedor pueda acceder a internet:
   ```bash
   docker-compose exec backend ping -c 3 api.anthropic.com
   ```

### El frontend no puede conectarse al backend

1. Verifica que el backend esté levantado y saludable:
   ```bash
   docker-compose ps
   curl http://localhost:8000/health
   ```

### Ver logs detallados

```bash
# Logs de todos los servicios
docker-compose logs -f --tail=100

# Solo errores del backend
docker-compose logs backend | grep ERROR
```

### Limpiar todo y empezar de cero

```bash
# Parar todo, limpiar volúmenes e imágenes
docker-compose down -v --rmi all

# Limpiar cache de Docker
docker system prune -a

# Reconstruir desde cero
docker-compose build --no-cache
docker-compose up
```

## Producción

Para producción, considera:

1. **Cambiar variables de entorno** en el `.env`:
   ```bash
   ENVIRONMENT=production
   LOG_LEVEL=WARNING
   ```

2. **Usar un gestor de secretos** en lugar de archivos `.env`

3. **Configurar un reverse proxy** (Nginx, Traefik) delante de los servicios

4. **Habilitar HTTPS** con Let's Encrypt

5. **Monitoreo y logging centralizado** (Prometheus, Grafana, ELK Stack)

## Multi-stage Builds

Ambos Dockerfiles usan multi-stage builds para optimizar el tamaño de las imágenes:

- **Backend**: ~200MB (vs ~1GB sin multi-stage)
- **Frontend**: ~50MB (vs ~500MB sin multi-stage)

## Seguridad

- ✅ Usuarios no-root en ambos contenedores
- ✅ Multi-stage builds minimizan superficie de ataque
- ✅ Health checks para monitoreo
- ✅ Volúmenes read-only cuando es posible
- ✅ Network isolation entre servicios

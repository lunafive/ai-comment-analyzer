"""
Punto de entrada de la aplicación FastAPI
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes
from app.core.config import settings
from app.utils.logger import setup_logger

# Configurar logger
logger = setup_logger()

# Crear instancia de la app
app = FastAPI(
    title="AI Comment Analyzer",
    description="API para análisis de sentimiento y resumen de comentarios usando IA",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS (importante para llamadas desde frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios concretos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rutas
app.include_router(routes.router, prefix="/api/v1", tags=["analysis"])

@app.on_event("startup")
async def startup_event():
    """Acciones al iniciar la aplicación"""
    logger.info(f"Iniciando {settings.APP_NAME} en modo {settings.ENVIRONMENT}")
    # Aquí cargaremos el modelo de IA más adelante

@app.on_event("shutdown")
async def shutdown_event():
    """Acciones al cerrar la aplicación"""
    logger.info("Apagando aplicación")

@app.get("/")
async def root():
    """Endpoint raíz para verificar que la API está funcionando"""
    return {
        "message": f"Bienvenido a {settings.APP_NAME}",
        "status": "online",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """Endpoint para verificar el estado de la API"""
    return {"status": "healthy"}
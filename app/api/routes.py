"""
Definición de las rutas de la API
"""
from fastapi import APIRouter, HTTPException, Depends
from app.api.schemas import CommentRequest, SentimentResponse, ErrorResponse
from app.services.analyzer import SentimentAnalyzer
from app.utils.rate_limiter import RateLimiter
from app.utils.logger import setup_logger
from app.core.config import settings

router = APIRouter()
logger = setup_logger()

# Inicializar el analizador de sentimiento (se cargará al primer uso)
analyzer = SentimentAnalyzer()

# Inicializar rate limiter (10 requests por minuto por defecto)
rate_limiter = RateLimiter(
    max_requests=settings.RATE_LIMIT_REQUESTS,
    period_seconds=settings.RATE_LIMIT_PERIOD_SECONDS
)

@router.post(
    "/analyze",
    response_model=SentimentResponse,
    responses={429: {"model": ErrorResponse}, 400: {"model": ErrorResponse}}
)
async def analyze_comment(request: CommentRequest, client_ip: str = Depends(lambda: "unknown")):
    """
    Analiza el sentimiento de un comentario usando IA.
    Incluye rate limiting por IP.
    """
    # Rate limiting: cada IP tiene límite
    if not rate_limiter.allow_request(client_ip):
        logger.warning(f"Rate limit excedido para IP {client_ip}")
        raise HTTPException(status_code=429, detail="Too many requests. Try later.")
    
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="El texto no puede estar vacío")
    
    try:
        result = await analyzer.analyze(request.text)
        logger.info(f"Análisis completado para IP {client_ip}: {result['sentiment']}")
        return SentimentResponse(**result)
    except Exception as e:
        logger.error(f"Error en análisis: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/metrics")
async def get_metrics():
    """Endpoint para monitoreo (número de requests por IP)"""
    return rate_limiter.get_metrics()
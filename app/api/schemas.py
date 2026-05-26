"""
Esquemas Pydantic para validación de requests/responses
"""
from pydantic import BaseModel, Field
from typing import Optional, Literal

class CommentRequest(BaseModel):
    """Request para analizar un comentario"""
    text: str = Field(..., min_length=1, max_length=1000, description="Texto del comentario")
    language: Optional[str] = Field("en", description="Idioma del texto (en/es)")

class SentimentResponse(BaseModel):
    """Respuesta del análisis de sentimiento"""
    sentiment: Literal["POSITIVE", "NEGATIVE", "NEUTRAL"]
    confidence: float = Field(..., ge=0, le=1)
    summary: Optional[str] = Field(None, description="Resumen del texto (opcional)")

class HealthResponse(BaseModel):
    status: str

class ErrorResponse(BaseModel):
    error: str
    detail: str
"""
Integración con modelo de Hugging Face para análisis de sentimiento
"""
from transformers import pipeline
from app.core.config import settings
from app.utils.logger import setup_logger

logger = setup_logger()

class SentimentModel:
    def __init__(self):
        self.pipeline = None
    
    def load_model(self):
        """Carga el pipeline de sentiment analysis desde Hugging Face"""
        logger.info(f"Cargando modelo {settings.MODEL_NAME}...")
        device = 0 if settings.USE_CUDA else -1  # -1 = CPU, 0 = CUDA
        self.pipeline = pipeline(
            "sentiment-analysis",
            model=settings.MODEL_NAME,
            device=device
        )
        logger.info("Modelo cargado correctamente")
    
    def predict(self, text: str) -> dict:
        """
        Realiza la predicción de sentimiento.
        Retorna dict con 'label' y 'score'.
        """
        if not self.pipeline:
            raise RuntimeError("Modelo no cargado")
        
        result = self.pipeline(text)[0]
        # Normalizar etiquetas: POSITIVE, NEGATIVE (Hugging Face a veces devuelve 1 star, etc.)
        label = result['label']
        score = result['score']
        
        # Algunos modelos devuelven LABEL_0 / LABEL_1
        if label == "LABEL_0":
            label = "NEGATIVE"
        elif label == "LABEL_1":
            label = "POSITIVE"
        
        # Forzar mayúsculas consistentes
        label = label.upper()
        
        return {"label": label, "score": round(score, 4)}
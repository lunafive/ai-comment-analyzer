"""
Servicio de análisis de sentimiento usando Hugging Face Transformers
"""
from app.models.sentiment_model import SentimentModel
from app.utils.logger import setup_logger
import asyncio

logger = setup_logger()

class SentimentAnalyzer:
    def __init__(self):
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Carga el modelo de IA (perezosa, en el primer uso realmente se carga dentro del método analyze)"""
        # La carga real se hará dentro del método analyze para evitar bloquear el inicio
        pass
    
    async def analyze(self, text: str) -> dict:
        """
        Analiza el sentimiento del texto.
        Retorna un diccionario con sentiment, confidence y summary.
        """
        # Cargar el modelo solo la primera vez (lazy loading)
        if self.model is None:
            self.model = SentimentModel()
            # La carga sucede en el constructor de SentimentModel
            await asyncio.to_thread(self.model.load_model)
        
        # Ejecutar predicción en un hilo separado (porque Transformers es blocking)
        result = await asyncio.to_thread(self.model.predict, text)
        
        return {
            "sentiment": result["label"],
            "confidence": result["score"],
            "summary": None  # Podrías añadir summarization después
        }
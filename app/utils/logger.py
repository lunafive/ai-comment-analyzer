"""
Configuración de logging para la aplicación
"""
import logging
import sys

def setup_logger(name: str = "ai_analyzer") -> logging.Logger:
    """
    Configura y retorna un logger con formato estructurado
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # Handler para consola
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    
    # Formato incluye timestamp, nivel, mensaje
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    console_handler.setFormatter(formatter)
    
    # Evitar duplicados
    if not logger.handlers:
        logger.addHandler(console_handler)
    
    return logger
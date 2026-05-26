# 🧠 AI Comment Analyzer

**API para análisis de sentimiento de comentarios usando IA (Transformers) + FastAPI**

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)](https://fastapi.tiangolo.com/)
[![Hugging Face](https://img.shields.io/badge/🤗-Transformers-yellow.svg)](https://huggingface.co/)

---

## 📌 Descripción (para stakeholders no técnicos)

Este proyecto expone una **API REST** que recibe un texto (ej. comentario de usuario) y devuelve si su sentimiento es **positivo, negativo o neutral**, junto con un nivel de confianza. Está pensado para integrarse fácilmente en sistemas de atención al cliente, redes sociales, o encuestas.

**Valor de negocio**:

- Automatiza el análisis de opiniones a gran escala.
- Escala horizontalmente (preparado para Docker y Redis).
- Protegido contra abusos (rate limiting por IP).

---

## 🏗️ Arquitectura y decisiones técnicas

| Capa              | Tecnología                                | Responsabilidad                                                                                   |
| ----------------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------- |
| API               | FastAPI                                   | Endpoints, validación con Pydantic, documentación automática (/docs)                              |
| Lógica de negocio | Python asyncio                            | Coordinación entre rate limiter, modelo de IA y respuesta                                         |
| Modelo IA         | Hugging Face Transformers + PyTorch (CPU) | Análisis de sentimiento con modelo preentrenado `distilbert-base-uncased-finetuned-sst-2-english` |
| Rate limiting     | Token Bucket casero                       | 10 requests por minuto por IP (configurable)                                                      |
| Logging           | logging estándar + formato estructurado   | Trazabilidad de peticiones y errores                                                              |
| Configuración     | python-dotenv + variables de entorno      | Separación de entornos (dev/prod)                                                                 |

### ¿Por qué esta arquitectura?

- **Modular**: separación clara (routes → services → models). Fácil de testear y mantener.
- **Escalable**: stateless + preparado para Redis como caché distribuida (opcional).
- **Segura**: rate limiting por IP, validación estricta de entrada.
- **Lista para producción**: Docker, logging, healthchecks.

---

## 🚀 Empezar (ejecutar localmente)

### Requisitos

- Python 3.9 o superior
- Git (opcional)

### Pasos

```bash
# 1. Clonar o descargar el proyecto
git clone https://github.com/lunafive/ai-comment-analyzer.git
cd ai-comment-analyzer

# 2. Crear y activar entorno virtual
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# (Opcional, si hay problemas con torch en Windows CPU)
# pip install torch==2.9.0 --index-url https://download.pytorch.org/whl/cpu

# 4. Configurar variables de entorno (opcional)
cp .env.example .env
# Edita .env si quieres cambiar límites o el modelo

# 5. Ejecutar la API
uvicorn app.main:app --reload
```

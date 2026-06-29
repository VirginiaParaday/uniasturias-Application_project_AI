# ⚖️ JustIA Colombia

**Asistente Jurídico Inteligente basado en Inteligencia Artificial para la legislación colombiana.**

JustIA Colombia es un proyecto desarrollado en Python que implementa una arquitectura **RAG (Retrieval-Augmented Generation)** para responder consultas jurídicas utilizando documentos normativos colombianos, recuperación semántica y modelos de lenguaje modernos.

# 👨‍💻 Autor

**Carlos Mauricio Martínez Sarmiento**
---

## 📌 Características

- Arquitectura basada en **Clean Architecture**.
- Procesamiento de documentos jurídicos.
- Lectura de corpus en formato TXT con metadatos YAML.
- Generación de **Embeddings** mediante Sentence Transformers.
- Almacenamiento vectorial en memoria.
- Búsqueda semántica.
- Búsqueda híbrida (semántica + palabras clave).
- Re-ranking de resultados.
- Construcción de contexto (Context Builder).
- Preparado para integración con **Ollama** y modelos LLM.
- Diseño orientado a futuras APIs REST e interfaces web.

---

# 🏗️ Arquitectura

El proyecto sigue una arquitectura inspirada en **Clean Architecture**.

```
Presentation
        │
        ▼
Controllers
        │
        ▼
Use Cases
        │
        ▼
Services
        │
        ▼
Repositories
        │
        ▼
Domain
        │
        ▼
Infrastructure
```

La arquitectura busca mantener una separación clara entre la lógica del negocio, la infraestructura y la presentación, facilitando el mantenimiento y la evolución del sistema.

---

# 📂 Estructura del proyecto

```
justia-colombia/

├── data/
│   ├── corpus/
│   ├── embeddings/
│   └── indexes/
│
├── docs/
│
├── src/
│   ├── application/
│   ├── config/
│   ├── domain/
│   ├── infrastructure/
│   ├── presentation/
│   └── shared/
│
├── tests/
│
├── requirements.txt
├── README.md
└── main.py
```

---

# 🚀 Tecnologías utilizadas

## Backend

- Python

## Inteligencia Artificial

- Sentence Transformers
- Ollama
- Mistral

## Procesamiento

- NumPy
- Scikit-Learn

## API (Próximamente)

- FastAPI

## Frontend (Próximamente)

- React
- TypeScript
- Tailwind CSS
- Shadcn/UI

## Base de datos (Próximamente)

- PostgreSQL

## DevOps (Próximamente)

- Docker

---

# ⚙️ Instalación

## 1. Clonar el repositorio

```bash
git clone https://github.com/TU_USUARIO/justia-colombia.git

cd justia-colombia
```

---

## 2. Crear entorno virtual

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 4. Instalar Ollama

Descargar desde

https://ollama.com/

---

## 5. Descargar el modelo

```bash
ollama pull mistral
```

---

## 6. Ejecutar el proyecto

```bash
python main.py
```

---

# 📖 Flujo del sistema

```
Documento

↓

Reader

↓

Parser

↓

Cleaner

↓

Chunker

↓

Embeddings

↓

Vector Store

↓

Hybrid Search

↓

Re-ranking

↓

Context Builder

↓

Prompt Builder

↓

LLM (Ollama)

↓

Respuesta Jurídica
```

---

# 📄 Documentación

La documentación del proyecto se encuentra en la carpeta **docs/**.

| Documento | Descripción |
|-----------|-------------|
| architecture.md | Arquitectura del proyecto. |
| roadmap.md | Plan de evolución del sistema. |
| docs/README.md | Índice de la documentación. |
| guides/setup.md | Guía de instalación. |
| guides/corpus.md | Guía del corpus documental. |

---

# 📅 Roadmap

El proyecto evoluciona mediante versiones incrementales.

- ✅ Arquitectura Base
- 🚧 Motor RAG
- ⏳ API REST
- ⏳ Interfaz Web
- ⏳ Persistencia
- ⏳ IA Generativa
- ⏳ Seguridad
- ⏳ Optimización
- ⏳ Despliegue
- ⏳ MVP 1.0

---

# 🎯 Objetivos del proyecto

- Facilitar consultas jurídicas mediante Inteligencia Artificial.
- Aplicar técnicas modernas de recuperación semántica.
- Implementar un flujo completo RAG.
- Construir una base sólida para futuras aplicaciones legales.
- Servir como proyecto académico y demostración técnica.

---

# 👨‍💻 Autor

**Ailo Gibson Brand**

Proyecto desarrollado como parte del programa de Especialización en Desarrollo de Software de la Corporación Universitaria de Asturias.

---

# 📄 Licencia

Este proyecto se distribuye con fines académicos y de aprendizaje.
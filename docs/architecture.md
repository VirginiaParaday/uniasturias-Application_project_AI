# Arquitectura del Proyecto

## JustIA Colombia

Versión: MVP 1.0

---

# Descripción

JustIA Colombia es un asistente jurídico basado en Inteligencia Artificial que utiliza la arquitectura RAG (Retrieval-Augmented Generation) para responder consultas sobre normativa colombiana.

El sistema procesa documentos jurídicos, genera embeddings semánticos y recupera la información más relevante para responder preguntas de los usuarios.

---

# Arquitectura

El proyecto sigue una arquitectura basada en capas inspirada en Clean Architecture.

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

Cada capa tiene una única responsabilidad.

---

# Capas

## Presentation

Responsable de la interacción con el usuario.

Contiene:

- Consola
- Controllers
- API (futuro)

---

## Application

Coordina la lógica del sistema.

Contiene:

- DTO
- Loaders
- Mappers
- Services
- Use Cases

---

## Domain

Representa el negocio.

Contiene:

- Entities
- Value Objects
- Repository Interfaces

No depende de ninguna otra capa.

---

## Infrastructure

Implementa la tecnología utilizada por el sistema.

Contiene:

- IA
- Embeddings
- LLM
- Procesamiento de documentos
- Repositorios
- Vector Store

---

# Flujo de carga

```
Documento TXT

↓

Reader

↓

Parser YAML

↓

Cleaner

↓

Mapper

↓

LegalDocument

↓

Chunker

↓

LegalChunk

↓

Embedding Generator

↓

Vector Store
```

---

# Flujo de consulta

```
Usuario

↓

Controller

↓

QueryLegalDocumentsUseCase

↓

SemanticSearchService

↓

Vector Store

↓

Top-K Results

↓

Respuesta
```

---

# Componentes principales

## Entidades

- LegalDocument
- LegalChunk
- LegalEmbedding

---

## Servicios

- ChunkService
- EmbeddingService
- DocumentProcessingService
- SemanticSearchService

---

## Casos de uso

- QueryLegalDocumentsUseCase

---

## Repositorios

- LegalDocumentMemoryRepository
- LegalChunkMemoryRepository

---

## Vector Store

Actualmente:

- InMemoryVectorStore

Futuro:

- FAISS
- ChromaDB

---

## Modelo IA

Sentence Transformers

Modelo utilizado:

```
paraphrase-multilingual-MiniLM-L12-v2
```

---

# Próximas versiones

- FAISS
- Ollama
- FastAPI
- React
- PostgreSQL
- Docker
- JWT
- Historial de consultas
- Panel administrativo

---

# Principios utilizados

- SOLID
- Clean Architecture
- Separación de responsabilidades
- Dependency Injection
- DTO Pattern
- Repository Pattern
- Service Layer
- Use Case Pattern
- RAG Architecture

---

# Objetivo final

Construir un asistente jurídico colombiano basado en IA capaz de responder consultas jurídicas utilizando recuperación semántica y modelos de lenguaje modernos.
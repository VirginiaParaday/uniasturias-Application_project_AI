# Roadmap del Proyecto

## JustIA Colombia

**Versión actual:** 0.1.0

**Objetivo:** Construir un asistente jurídico colombiano basado en Inteligencia Artificial utilizando arquitectura RAG y modelos de lenguaje modernos.

---

# Visión

JustIA Colombia busca convertirse en una plataforma capaz de consultar, interpretar y responder preguntas sobre la legislación colombiana mediante técnicas de Inteligencia Artificial, recuperación semántica y modelos de lenguaje.

---

# Estado del proyecto

| Versión | Estado | Descripción       |
| ------- | :----: | ----------------- |
| 0.1     |    ✅   | Arquitectura base |
| 0.2     |    ⏳   | Motor RAG         |
| 0.3     |    ⏳   | API REST          |
| 0.4     |    ⏳   | Interfaz Web      |
| 0.5     |    ⏳   | Base de datos     |
| 0.6     |    ⏳   | IA Generativa     |
| 1.0     |    ⏳   | MVP Completo      |

---

# Versión 0.1 - Arquitectura Base

## Objetivo

Construir la estructura inicial del proyecto siguiendo Clean Architecture.

### Funcionalidades

* [x] Arquitectura por capas.
* [x] Entidades del dominio.
* [x] Value Objects.
* [x] Repositorios.
* [x] DTO.
* [x] Casos de uso.
* [x] Servicios.
* [x] Controladores.
* [x] Menú por consola.
* [x] Contenedor de dependencias.

---

# Versión 0.2 - Motor RAG

## Objetivo

Implementar un motor de recuperación semántica.

### Funcionalidades

* [x] Lectura de documentos.
* [x] Parser YAML.
* [x] Limpieza de texto.
* [x] Generación de chunks.
* [x] Embeddings.
* [x] Vector Store en memoria.
* [x] Búsqueda semántica.
* [x] Top-K Retrieval.
* [ ] Context Builder.
* [ ] Re-ranking de resultados.
* [ ] Búsqueda híbrida (vector + palabras clave).

---

# Versión 0.3 - API REST

## Objetivo

Exponer JustIA mediante servicios HTTP.

### Funcionalidades

* [ ] FastAPI.
* [ ] Swagger/OpenAPI.
* [ ] Endpoint de consulta.
* [ ] Endpoint de documentos.
* [ ] Endpoint de estadísticas.
* [ ] Endpoint de reconstrucción del índice.
* [ ] Manejo de errores.
* [ ] Validación de solicitudes.

---

# Versión 0.4 - Interfaz Web

## Objetivo

Crear una interfaz moderna para los usuarios.

### Funcionalidades

* [ ] React.
* [ ] TypeScript.
* [ ] Tailwind CSS.
* [ ] Shadcn/UI.
* [ ] Chat jurídico.
* [ ] Historial de consultas.
* [ ] Panel de estadísticas.
* [ ] Gestión de documentos.

---

# Versión 0.5 - Persistencia

## Objetivo

Persistir la información del sistema.

### Funcionalidades

* [ ] PostgreSQL.
* [ ] SQLAlchemy.
* [ ] Migraciones.
* [ ] Persistencia de documentos.
* [ ] Persistencia de embeddings.
* [ ] Persistencia de consultas.

---

# Versión 0.6 - IA Generativa

## Objetivo

Generar respuestas utilizando un modelo de lenguaje.

### Funcionalidades

* [ ] Ollama.
* [ ] Mistral.
* [ ] Llama.
* [ ] DeepSeek.
* [ ] Construcción del contexto RAG.
* [ ] Prompt Engineering.
* [ ] Citación de fuentes.
* [ ] Respuestas explicables.

---

# Versión 0.7 - Seguridad

## Objetivo

Incorporar autenticación y autorización.

### Funcionalidades

* [ ] JWT.
* [ ] Inicio de sesión.
* [ ] Registro de usuarios.
* [ ] Roles.
* [ ] Permisos.

---

# Versión 0.8 - Optimización

## Objetivo

Mejorar el rendimiento.

### Funcionalidades

* [ ] FAISS.
* [ ] ChromaDB.
* [ ] Caché.
* [ ] Consultas asíncronas.
* [ ] Optimización de embeddings.

---

# Versión 0.9 - Despliegue

## Objetivo

Preparar el sistema para producción.

### Funcionalidades

* [ ] Docker.
* [ ] Docker Compose.
* [ ] Variables de entorno.
* [ ] CI/CD.
* [ ] GitHub Actions.

---

# Versión 1.0 - MVP

## Objetivo

Publicar la primera versión funcional de JustIA Colombia.

### Funcionalidades

* [ ] Consultas jurídicas mediante IA.
* [ ] Recuperación semántica.
* [ ] Generación de respuestas.
* [ ] API REST.
* [ ] Interfaz Web.
* [ ] Gestión documental.
* [ ] Autenticación.
* [ ] Historial de consultas.
* [ ] Estadísticas.
* [ ] Despliegue en producción.

---

# Tecnologías

## Backend

* Python
* FastAPI

## Inteligencia Artificial

* Sentence Transformers
* Ollama
* FAISS
* ChromaDB

## Base de datos

* PostgreSQL

## Frontend

* React
* TypeScript
* Tailwind CSS
* Shadcn/UI

## DevOps

* Docker
* GitHub Actions

---

# Estado actual

**Versión en desarrollo:** **0.2 - Motor RAG**

Actualmente el proyecto cuenta con una arquitectura sólida basada en Clean Architecture, procesamiento de documentos jurídicos, generación de embeddings y búsqueda semántica. Las siguientes etapas estarán enfocadas en enriquecer el motor RAG, integrar modelos de lenguaje, exponer una API REST y desarrollar una interfaz web moderna.

# Roadmap del Proyecto

## JustIA Colombia

**Versión actual:** 0.2.0

**Objetivo:** Construir un asistente jurídico colombiano basado en Inteligencia Artificial utilizando arquitectura RAG (Retrieval-Augmented Generation) y modelos de lenguaje modernos.

---

# Visión

JustIA Colombia busca convertirse en una plataforma capaz de consultar, interpretar y responder preguntas sobre la legislación colombiana mediante técnicas de Inteligencia Artificial, recuperación semántica y modelos de lenguaje, proporcionando respuestas fundamentadas en fuentes jurídicas oficiales.

---

# Estado del proyecto

| Versión | Estado | Descripción |
| ------- | :----: | ----------- |
| 0.1 | ✅ | Arquitectura base |
| 0.2 | 🚧 | Motor RAG |
| 0.3 | ⏳ | API REST |
| 0.4 | ⏳ | Interfaz Web |
| 0.5 | ⏳ | Persistencia |
| 0.6 | ⏳ | IA Generativa |
| 0.7 | ⏳ | Seguridad |
| 0.8 | ⏳ | Optimización |
| 0.9 | ⏳ | Despliegue |
| 1.0 | ⏳ | MVP |

---

# Versión 0.1 - Arquitectura Base

## Objetivo

Construir la estructura inicial del proyecto siguiendo los principios de Clean Architecture.

### Funcionalidades

- [x] Arquitectura por capas.
- [x] Entidades del dominio.
- [x] Value Objects.
- [x] Interfaces de repositorios.
- [x] Repositorios en memoria.
- [x] DTO (Data Transfer Objects).
- [x] Casos de uso.
- [x] Servicios de aplicación.
- [x] Controladores.
- [x] Menú por consola.
- [x] Contenedor de dependencias.
- [x] Documentación de arquitectura.
- [x] Roadmap del proyecto.

---

# Versión 0.2 - Motor RAG

## Objetivo

Implementar un motor de recuperación semántica para consultas jurídicas.

### Funcionalidades

- [x] Lectura de documentos.
- [x] Parser YAML.
- [x] Limpieza de texto.
- [x] Generación de chunks.
- [x] Embeddings.
- [x] Vector Store en memoria.
- [x] Búsqueda semántica.
- [x] Top-K Retrieval.
- [x] Búsqueda híbrida (vector + palabras clave).
- [x] Re-ranking de resultados.
- [x] Context Builder.
- [ ] Prompt Builder.
- [ ] Integración con Ollama.
- [ ] Generación de respuestas mediante LLM.
- [ ] Citación automática de fuentes.
- [ ] Respuestas explicables.

---

# Versión 0.3 - API REST

## Objetivo

Exponer JustIA Colombia mediante servicios HTTP utilizando FastAPI.

### Funcionalidades

- [ ] FastAPI.
- [ ] Swagger / OpenAPI.
- [ ] Endpoint de consulta jurídica.
- [ ] Endpoint de documentos.
- [ ] Endpoint de estadísticas.
- [ ] Endpoint de reconstrucción del índice.
- [ ] Manejo centralizado de errores.
- [ ] Validación de solicitudes.

---

# Versión 0.4 - Interfaz Web

## Objetivo

Desarrollar una interfaz moderna para la interacción con el asistente jurídico.

### Funcionalidades

- [ ] React.
- [ ] TypeScript.
- [ ] Tailwind CSS.
- [ ] Shadcn/UI.
- [ ] Chat jurídico.
- [ ] Historial de consultas.
- [ ] Panel de estadísticas.
- [ ] Gestión de documentos.

---

# Versión 0.5 - Persistencia

## Objetivo

Persistir la información del sistema.

### Funcionalidades

- [ ] PostgreSQL.
- [ ] SQLAlchemy.
- [ ] Migraciones.
- [ ] Persistencia de documentos.
- [ ] Persistencia de embeddings.
- [ ] Persistencia de consultas.
- [ ] Persistencia del historial.

---

# Versión 0.6 - IA Generativa

## Objetivo

Integrar modelos de lenguaje para generar respuestas jurídicas.

### Funcionalidades

- [ ] Integración con Ollama.
- [ ] Modelo Mistral.
- [ ] Compatibilidad con Llama.
- [ ] Compatibilidad con DeepSeek.
- [ ] Prompt Engineering.
- [ ] Respuestas fundamentadas.
- [ ] Citación de fuentes.
- [ ] Respuestas explicables.

---

# Versión 0.7 - Seguridad

## Objetivo

Incorporar autenticación y autorización.

### Funcionalidades

- [ ] JWT.
- [ ] Inicio de sesión.
- [ ] Registro de usuarios.
- [ ] Roles.
- [ ] Permisos.

---

# Versión 0.8 - Optimización

## Objetivo

Mejorar el rendimiento del sistema.

### Funcionalidades

- [ ] FAISS.
- [ ] ChromaDB.
- [ ] Caché.
- [ ] Consultas asíncronas.
- [ ] Optimización de embeddings.
- [ ] Optimización del tiempo de respuesta.

---

# Versión 0.9 - Despliegue

## Objetivo

Preparar el sistema para producción.

### Funcionalidades

- [ ] Docker.
- [ ] Docker Compose.
- [ ] Variables de entorno.
- [ ] CI/CD.
- [ ] GitHub Actions.

---

# Versión 1.0 - MVP

## Objetivo

Publicar la primera versión funcional de JustIA Colombia.

### Funcionalidades

- [ ] Consultas jurídicas mediante IA.
- [ ] Recuperación semántica.
- [ ] Generación de respuestas.
- [ ] API REST.
- [ ] Interfaz Web.
- [ ] Gestión documental.
- [ ] Historial de consultas.
- [ ] Estadísticas.
- [ ] Despliegue en producción.

---

# Tecnologías

## Backend

- Python
- FastAPI

## Inteligencia Artificial

- Sentence Transformers
- Ollama
- Mistral

## Procesamiento de Datos

- NumPy
- Scikit-Learn

## Base de datos

- PostgreSQL

## Frontend

- React
- TypeScript
- Tailwind CSS
- Shadcn/UI

## DevOps

- Docker
- GitHub Actions

---

# Estado actual

**Versión en desarrollo:** **0.2 - Motor RAG**

Actualmente JustIA Colombia cuenta con una arquitectura basada en Clean Architecture y un motor de recuperación semántica funcional. El sistema permite cargar documentos jurídicos, procesarlos, generar embeddings, indexarlos en un almacén vectorial y recuperar los fragmentos más relevantes mediante búsqueda semántica, búsqueda híbrida y re-ranking. Las siguientes etapas estarán enfocadas en integrar un modelo de lenguaje mediante Ollama para completar el flujo RAG, exponer la funcionalidad mediante una API REST con FastAPI y desarrollar una interfaz web moderna.

---

# Estado de avance

| Módulo | Avance |
| ------- | :----: |
| Arquitectura | 100 % |
| Procesamiento documental | 100 % |
| Motor de búsqueda | 90 % |
| Motor RAG | 70 % |
| API REST | 0 % |
| Interfaz Web | 0 % |
| Persistencia | 0 % |
| Seguridad | 0 % |
| Optimización | 0 % |
| Despliegue | 0 % |

---

# Avance general del proyecto

**Progreso estimado:** **≈ 45 %**

La arquitectura y el procesamiento documental se encuentran consolidados. Actualmente el desarrollo se centra en completar el motor RAG mediante la integración de modelos de lenguaje con Ollama. Posteriormente se implementará la API REST, la interfaz web y el despliegue del sistema hasta alcanzar la versión 1.0 del MVP.
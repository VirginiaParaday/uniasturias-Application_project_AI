# Corpus Jurídico - JustIA Colombia

## Objetivo

El corpus jurídico es el conjunto de documentos utilizados por JustIA Colombia para construir el índice vectorial y responder consultas mediante búsqueda semántica (RAG).

Todos los documentos deben seguir una estructura y formato estandarizados para garantizar una correcta indexación.

---

# Estructura del corpus

```text
data/
└── corpus/
    ├── administrative/
    ├── civil/
    ├── commercial/
    ├── constitutional/
    ├── criminal/
    ├── family/
    ├── labor/
    └── tax/
```

Cada carpeta representa un área del Derecho colombiano.

---

# Convención de nombres

Los archivos deben cumplir las siguientes reglas:

* Utilizar únicamente letras minúsculas.
* Separar palabras con guion bajo (_).
* No utilizar espacios.
* No utilizar caracteres especiales.

Ejemplos:

```text
codigo_sustantivo_trabajo.txt

constitucion_politica.txt

codigo_civil.txt

contrato_trabajo.txt
```

---

# Formato del documento

Todos los documentos deben utilizar YAML Front Matter.

Ejemplo:

```yaml
---
title: Código Sustantivo del Trabajo
type: Código
area: Derecho Laboral
jurisdiction: Nacional
status: Vigente
source: Ministerio de Justicia
---

Todo trabajador tiene derecho a vacaciones remuneradas después de cumplir un año de servicios.
```

---

# Metadatos obligatorios

| Campo        | Descripción                |
| ------------ | -------------------------- |
| title        | Nombre del documento       |
| type         | Tipo de documento jurídico |
| area         | Área del Derecho           |
| jurisdiction | Jurisdicción               |
| status       | Estado del documento       |
| source       | Fuente oficial             |

---

# Tipos de documento

Ejemplos:

* Constitución
* Código
* Ley
* Decreto
* Sentencia
* Concepto Jurídico
* Circular
* Resolución

---

# Áreas del Derecho

* Derecho Constitucional
* Derecho Civil
* Derecho Laboral
* Derecho Penal
* Derecho Comercial
* Derecho Tributario
* Derecho Administrativo
* Derecho de Familia

---

# Buenas prácticas

* Un documento por archivo.
* Utilizar únicamente codificación UTF-8.
* Mantener el contenido limpio, sin HTML.
* No incluir encabezados o pies de página innecesarios.
* Utilizar siempre fuentes oficiales.

---

# Flujo de procesamiento

Cada documento sigue el siguiente proceso:

```text
Documento

↓

TextFileReader

↓

YamlFrontMatterParser

↓

TextCleaner

↓

TextChunker

↓

EmbeddingGenerator

↓

Vector Store

↓

Semantic Search

↓

Respuesta RAG
```

---

# Próximas mejoras

En futuras versiones del proyecto se incorporarán nuevos metadatos:

* language
* country
* version
* published_at
* keywords
* tags
* author
* summary

Estos campos permitirán mejorar la calidad de la indexación y de las respuestas generadas por el sistema.

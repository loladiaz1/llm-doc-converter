# llm-doc-converter

## Overview

LLM Document Converter is a Python library designed to transform documents into optimized formats for Large Language Models (LLMs).

The main objective is to reduce unnecessary tokens while preserving the semantic information of the original document.

The first supported format is PDF.

The project is designed for enterprise environments where documents must be processed locally without sending data to external services.

---

## Main Features (Current / Planned)

### PDF Processing

- Extract text from PDF documents.
- Preserve document structure.
- Detect pages and content blocks.

### LLM Optimization

The optimizer pipeline will remove:

- Repeated headers.
- Repeated footers.
- Page numbers.
- Unnecessary metadata.
- Duplicate content.
- Excessive whitespace.

### Table Optimization

Tables will not be exported as visual Markdown tables.

Instead, they will be transformed into compact semantic representations optimized for LLM consumption.

Example:

Input: table

Output: Clients[
{Client:John,Country:USA,Risk:High},
{Client:Maria,Country:Argentina,Risk:Low}
]

---

# Architecture

The project follows a modular architecture:

PDF

↓

Parser

↓

Internal Document Model

↓

Structure Analyzer

↓

Token Optimizers

↓

Exporter

↓

Markdown / JSON / Text

---

# Project Structure

llm-doc-converter/

├── src/
│   └── llmdoc/
│       ├── core/
│       │   ├── document.py
│       │   ├── page.py
│       │   └── block.py
│       │
│       ├── parsers/
│       │   └── pdf.py
│       │
│       ├── optimizers/
│       │   ├── headers.py
│       │   ├── footers.py
│       │   ├── tables.py
│       │   └── duplicates.py
│       │
│       ├── exporters/
│       │   ├── markdown.py
│       │   └── json.py
│       │
│       └── converter.py
│
├── tests/
├── docs/
├── examples/
├── requirements.txt
├── requirements-dev.txt
└── pyproject.toml

---

# Requirements

## Python

Required:
Python 3.12+

Supported operating systems:

- macOS
- Windows
- Linux

The library avoids OS-specific dependencies and uses cross-platform Python libraries.

---

# Installation

## Clone repository

```bash
git clone <repository-url>

cd llm-doc-converter

python -m venv .venv

.venv\Scripts\activate

Install dependencies

Production dependencies:
pip install -r requirements.txt

Development dependencies:
pip install -r requirements-dev.txt


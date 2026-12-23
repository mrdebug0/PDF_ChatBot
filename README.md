<div align="center">

# PDBOT — AI PDF Chatbot
### Ask questions. Understand your documents.

A lightweight document question-answering application that lets users upload PDFs and ask questions in natural language.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Backend-Flask-000000?logo=flask)](https://flask.palletsprojects.com/)
[![AI](https://img.shields.io/badge/AI-OpenRouter-6C5CE7)](https://openrouter.ai/)
[![Repository](https://img.shields.io/badge/Source-GitHub-181717?logo=github)](https://github.com/mrdebug0/PDF_ChatBot)

</div>

---

## Overview

PDBOT is an AI-powered PDF assistant built with Flask. It extracts text from uploaded PDF documents and sends the relevant document context together with the user's question to an LLM through OpenRouter. The application then displays a natural-language response grounded in the available document text.

## Contents

- [Features](#-features)
- [How It Works](#-how-it-works)
- [Technology Stack](#-technology-stack)
- [Getting Started](#-getting-started)
- [Configuration](#-configuration)
- [Use Cases](#-use-cases)

## ✨ Features

| Feature | Description |
|---|---|
| PDF upload | Upload a PDF document through the web interface. |
| Text extraction | Extract document text using PyPDF2. |
| Natural-language questions | Ask questions about the uploaded document in plain language. |
| Context-aware answers | Send extracted document context to an LLM through OpenRouter. |
| Simple web interface | Interact with documents through a straightforward Flask application. |

## 🔍 How It Works

```text
PDF upload
    |
    v
Extract PDF text (PyPDF2)
    |
    v
User asks a question
    |
    v
Send question + document context to OpenRouter
    |
    v
Generate and display an AI response
```

## 🧰 Technology Stack

| Technology | Role |
|---|---|
| Python | Application logic |
| Flask | Backend web framework |
| HTML | Page structure |
| Tailwind CSS | Interface styling |
| PyPDF2 | PDF text extraction |
| OpenRouter API | LLM integration |

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- pip
- An OpenRouter API key

### 1. Clone the repository

```bash
git clone https://github.com/mrdebug0/PDF_ChatBot.git
cd PDF_ChatBot
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Keep API keys private. Do not commit your `.env` file.

### 5. Start the application

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## 🎯 Use Cases

- Finding information in notes and study material.
- Asking questions about reports and reference documents.
- Reviewing long PDFs without manually searching every page.
- Exploring document-based AI question answering.

## 🔗 Links

- **Repository:** https://github.com/mrdebug0/PDF_ChatBot
- **GitHub profile:** https://github.com/mrdebug0
- **Portfolio:** https://mrdebug0.github.io/Portfolio/

## Author

**Prashant Menaria** · B.Tech Computer Science Engineering · Expected 2027

[GitHub](https://github.com/mrdebug0) · [LinkedIn](https://www.linkedin.com/in/prashant-menaria-43a7b4320/)

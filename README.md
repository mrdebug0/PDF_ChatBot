# PDBOT — AI-Powered PDF Question Answering

Chat with your PDF documents using natural language. PDBOT extracts document text and uses an LLM through OpenRouter to generate context-aware answers.

<p>
  <a href="https://github.com/mrdebug0/PDF_ChatBot">Source Code</a> ·
  <a href="https://github.com/mrdebug0">GitHub Profile</a> ·
  <a href="https://www.linkedin.com/in/prashant-menaria-43a7b4320/">LinkedIn</a>
</p>

---

**Chat with your documents. Get answers powered by AI.**

PDF Chatbot is an AI-powered web application that lets users interact with PDF documents through natural language. Upload a document, ask questions, and receive AI-generated answers based on its content.

## ✨ Features

- **PDF Upload:** Upload PDF documents for analysis.
- **Natural Language Queries:** Ask questions about your document in plain English.
- **AI-Powered Responses:** Generate contextual answers using an LLM.
- **Document-Based Interaction:** Get answers grounded in the extracted PDF text.
- **Simple Interface:** Clean and intuitive web experience.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web framework |
| HTML | Frontend structure |
| Tailwind CSS | UI styling |
| PyPDF2 | PDF text extraction |
| OpenRouter API | AI model integration |

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/mrdebug0/PDF_ChatBot.git
cd PDF_ChatBot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and add your OpenRouter API key:

```env
OPENROUTER_API_KEY=your_api_key_here
```

### 5. Run the application

```bash
python app.py
```

### 6. Open in your browser

Visit [http://127.0.0.1:5000](http://127.0.0.1:5000).

## 💡 How It Works

1. Upload a PDF document through the web interface.
2. Extract text from the uploaded document using PyPDF2.
3. Submit a question in natural language.
4. Send the document context and question to an AI model through OpenRouter.
5. Display the generated response in the application.

## 🎯 Project Objective

The goal of this project is to make information retrieval from PDF documents easier and more interactive by combining document processing with large language models.

## 👨‍💻 Author

**Prashant Menaria**

B.Tech Computer Science & Engineering

---

*Built with Python, Flask, and AI.*


---

## Author

**Prashant Menaria** · B.Tech Computer Science & Engineering (2027)

- GitHub: https://github.com/mrdebug0
- LinkedIn: https://www.linkedin.com/in/prashant-menaria-43a7b4320/

# HR_Assistant_Chatbot

# 🤖 AI HR Assistant

An intelligent Human Resource Assistant powered by Large Language Models (LLMs) that helps employees and HR teams quickly access company policies, leave information, attendance details, and other HR-related information through a conversational interface.

The application provides a user-friendly web interface built with Streamlit and leverages LangChain and Ollama to process user queries and generate contextual responses.

---

## 📌 Project Overview

Organizations often spend significant time answering repetitive HR-related questions regarding leave policies, attendance requirements, company rules, holidays, and employee benefits.

The AI HR Assistant automates these interactions by providing instant and accurate responses through a chatbot interface.

The system is designed to:

- Reduce HR workload
- Improve employee experience
- Provide instant policy-related answers
- Offer a simple conversational interface
- Enable easy integration with company knowledge bases

---

## 🚀 Features

### Employee Support
- Leave policy information
- Attendance calculation
- Holiday information
- Employee handbook assistance
- Company policy guidance

### AI Capabilities
- Natural language understanding
- Context-aware conversations
- Fast response generation
- Intelligent query processing

### User Interface
- Interactive chat interface
- Clean and responsive design
- Real-time response display
- Easy navigation

---

## 🏗️ System Architecture

```text
User
 │
 ▼
Streamlit Frontend
 │
 ▼
LangChain Agent
 │
 ├── HR Policy Tool
 ├── Attendance Calculator Tool
 ├── Leave Policy Tool
 └── Knowledge Base
 │
 ▼
Ollama LLM
 │
 ▼
Response Generation
 │
 ▼
User Interface
# 🎓 AI Learning Buddy

An AI-powered educational web application built using **Python, Streamlit, and Google Gemini AI** to help learners understand complex concepts through interactive explanations, real-world examples, quizzes, personalized feedback, and guided learning sessions.

---

## 🌐 Live Demo

The application can be accessed using the deployment link below:

🌐 **Live Demo:** [Click Here](https://phoniness-precision-dropper.ngrok-free.dev/)

Note:** The ngrok URL is temporary and changes whenever the Colab session is restarted.
## 📌 Project Overview

AI Learning Buddy is an intelligent tutoring application designed to make learning simple, engaging, and interactive. The application uses Google's Gemini AI model to provide beginner-friendly explanations and personalized learning support for a selected topic.

For this project, the default learning topic is **Linear Regression**, but the application is designed to be reusable for other educational topics by simply changing the topic input.

This project was developed as part of the **Infosys Springboard AI Capstone Project**.

---

## ✨ Features

- 📖 Explain concepts in simple language
- 🌍 Generate real-life examples
- ❓ Create AI-generated quizzes
- ✅ Evaluate learner answers with feedback
- 🎯 Full guided learning sessions
- 💬 Answer topic-related questions
- 🎨 Modern and responsive Streamlit interface
- 🔒 Secure Gemini API integration
- ☁️ Public deployment using ngrok

---

## 🛠️ Tech Stack

- Python 3.x
- Streamlit
- Google Gemini API
- Google Colab
- ngrok
- HTML & CSS (Custom UI Styling)

---

## 📂 Project Structure

```
AI_Learning_Buddy/
│
├── app.py                  # Main Streamlit application
├── config.py               # Application configuration
├── prompts.py              # Prompt templates
├── gemini_utils.py         # Gemini API integration
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
└── screenshots/            # Application screenshots (optional)
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Learning-Buddy.git
cd AI-Learning-Buddy
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Your Gemini API Key

Create an environment variable:

```python
import os
os.environ["GEMINI_API_KEY"] = "YOUR_API_KEY"
```

You can generate a free API key from:

https://aistudio.google.com/app/apikey

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

---

## 📚 Learning Activities

The AI Learning Buddy supports the following learning modes:

- Explain Concept
- Real-Life Example
- Generate Quiz
- Evaluate My Answer
- Full Learning Session
- Ask Anything (Topic Related)

---

## 📸 Sample Workflow

1. Enter a learning topic.
2. Select a learning activity.
3. Enter your question (optional for some activities).
4. Click **Generate Response**.
5. Receive an AI-generated response.

---

## 🎯 Default Topic

The default topic used for the capstone project is:

**Linear Regression**

However, users may explore other educational topics using the topic input field.

---

## 📦 Project Deliverables

This project includes:

- AI Buddy Persona
- Reusable Prompt Templates
- Sample Learning Conversation
- AI-Generated Quiz
- Reflection on AI Limitations
- Public Streamlit Deployment

---

## 🔐 API Security

This application uses the Google Gemini API.

For security reasons, API keys should never be hardcoded inside the source code. Instead, use environment variables.

---


## 👩‍💻 Author

**Eshani Banik**

B.Tech Computer Science & Engineering (AI & ML)

Infosys Springboard AI Capstone Project

---

## 📄 License

This project is developed for educational purposes as part of the Infosys Springboard AI Learning Buddy Capstone Project.

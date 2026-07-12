<div align="center">

# FAQ Chatbot using NLP

An AI-powered chatbot that answers user questions by finding the most relevant FAQ using Natural Language Processing, TF-IDF vectorization, and Cosine Similarity.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-NLP-green?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-ML-orange?style=for-the-badge&logo=scikitlearn)

</div>

---

# Overview

The FAQ Chatbot is an intelligent question-answering system developed as part of the **CodeAlpha Artificial Intelligence Internship**.

Instead of relying on exact keyword matching, the chatbot uses Natural Language Processing (NLP) techniques to understand user queries and retrieve the most relevant answer from a collection of Frequently Asked Questions.

The application provides a clean Streamlit interface where users can interact with the chatbot in real time.

---

# Features

- Interactive chatbot interface
- Natural Language Processing (NLP)
- Text preprocessing using NLTK
- Tokenization
- Stopword removal
- Lemmatization
- TF-IDF Vectorization
- Cosine Similarity matching
- JSON-based FAQ dataset
- Fast and lightweight implementation
- Easy to extend with new FAQs

---

# Demo

### Home Screen

<img width="850" height="450" alt="image" src="https://github.com/user-attachments/assets/7451b18c-be4f-4afd-a13f-93460070c871" />

---

### Chat Example

<img width="850" height="450" alt="image" src="https://github.com/user-attachments/assets/33f7653b-def6-465a-91f6-494a188c9125" />


---

# Project Structure

```
CodeAlpha_FAQChatbot
│
├── app.py
├── chatbot.py
├── faqs.json
├── requirements.txt
├── README.md
├── .gitignore
│
└── utils
    └── preprocess.py
```

---

# How It Works

The chatbot follows a simple NLP pipeline.

```
User Question
      │
      ▼
Text Preprocessing
      │
      ▼
Tokenization
      │
      ▼
Stopword Removal
      │
      ▼
Lemmatization
      │
      ▼
TF-IDF Vectorization
      │
      ▼
Cosine Similarity
      │
      ▼
Best Matching FAQ
      │
      ▼
Return Answer
```

---

# Technologies Used

| Category | Technologies |
|-----------|--------------|
| Language | Python |
| NLP | NLTK |
| Machine Learning | Scikit-learn |
| Similarity Matching | TF-IDF + Cosine Similarity |
| Interface | Streamlit |
| Data Storage | JSON |

---

# Installation

Clone the repository

```bash
git clone https://github.com/rameeshas2/CodeAlpha_FAQChatbot.git
```

Move into the project directory

```bash
cd CodeAlpha_FAQChatbot
```

Install dependencies

```bash
pip install -r requirements.txt
```

Download the required NLTK resources

```python
import nltk

nltk.download("punkt")
nltk.download("stopwords")
nltk.download("wordnet")
```

Run the application

```bash
streamlit run app.py
```

---

# Example Questions

Try asking questions like:

- What programs does the university offer?
- How do I apply for admission?
- What documents are required?
- Is hostel accommodation available?
- Are scholarships offered?
- What is the fee structure?
- How can I contact the admissions office?
- What are the office timings?

---

# Example Response

**User**

```
How can I apply for admission?
```

**Chatbot**

```
You can apply online through the university admission portal or visit the admissions office with the required documents.
```

---

# Future Improvements

- Semantic Search using Sentence Transformers
- Intent Classification
- Voice-based chatbot
- Multi-language support
- Conversation history
- Database integration
- OpenAI / Gemini API integration
- Retrieval-Augmented Generation (RAG)

---

# Skills Demonstrated

- Natural Language Processing
- Text Preprocessing
- Machine Learning
- Information Retrieval
- Cosine Similarity
- Python Development
- Streamlit
- JSON Data Handling

---

# Project Highlights

- Real-time FAQ matching
- Fast response generation
- Lightweight architecture
- Beginner-friendly code structure
- Easily customizable FAQ dataset
- Suitable for educational institutions and customer support

---

# Author

**Rameesha Shahid**

Final-Year Software Engineering Student

University of Lahore

Artificial Intelligence • Computer Vision • Machine Learning

**GitHub**

https://github.com/rameeshas2

**LinkedIn**

https://www.linkedin.com/in/rameesha-shahid2/

---

# License

This project was developed as part of the **CodeAlpha Artificial Intelligence Internship (Task 2)**.

---

<div align="center">

If you found this project helpful, consider giving it a ⭐ on GitHub.

</div>

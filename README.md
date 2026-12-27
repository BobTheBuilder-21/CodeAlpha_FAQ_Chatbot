
# CodeAlpha FAQ Chatbot

## Project Overview
This project is an interactive FAQ chatbot developed using Python and Machine Learning techniques. It answers predefined questions related to Artificial Intelligence and Programming.

## Application Preview

![FAQ Chatbot Interface](chatbot-ui.png)

## Features
- Interactive chat interface using Streamlit.
- FAQ-based question answering.
- Text preprocessing.
- TF-IDF vectorization.
- Cosine similarity for matching questions.
- Similarity threshold to reject unrelated questions.
- Conversation history.

## Technologies Used
- Python
- Streamlit
- Scikit-learn
- TF-IDF
- Cosine Similarity
- JSON

## How It Works
1. The chatbot stores predefined questions and answers in a JSON file.
2. User questions are cleaned using text preprocessing.
3. TF-IDF converts questions into numerical vectors.
4. Cosine similarity compares the user's question with stored FAQ questions.
5. The chatbot returns the answer with the highest similarity if it passes the threshold.
6. Otherwise, it displays a fallback response.

## Project Structure

```text
CodeAlpha_FAQ_Chatbot/
├── app.py
├── faqs.json
├── requirements.txt
└── README.md

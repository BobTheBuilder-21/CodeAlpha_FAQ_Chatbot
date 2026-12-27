
import streamlit as st
import json
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load FAQ data
with open("faqs.json", "r") as file:
    faqs = json.load(file)


# Text preprocessing
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text.strip()


# Prepare FAQ questions
questions = [faq["question"] for faq in faqs]

clean_questions = [
    preprocess_text(question)
    for question in questions
]


# Convert questions into TF-IDF vectors
vectorizer = TfidfVectorizer(stop_words="english")

faq_vectors = vectorizer.fit_transform(clean_questions)


# Find the best matching answer
def get_answer(user_question):

    cleaned_question = preprocess_text(user_question)

    if not cleaned_question:
        return "Please enter a valid question."

    user_vector = vectorizer.transform([cleaned_question])

    scores = cosine_similarity(user_vector, faq_vectors)

    best_index = scores.argmax()
    best_score = scores[0][best_index]

    if best_score < 0.30:
        return "Sorry, I could not find a relevant answer."

    return faqs[best_index]["answer"]


# Streamlit interface
st.title("AI FAQ Chatbot")

st.write("Ask me questions about Artificial Intelligence and Programming!")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# Accept user question
user_question = st.chat_input("Type your question here...")

if user_question:

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    answer = get_answer(user_question)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()

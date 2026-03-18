import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import FastEmbedEmbeddings
# from langchain_text_splitter import CharacterTextSplitter
from langchain_text_splitters import CharacterTextSplitter

from langchain_community.document_loaders import TextLoader
import os
from config import GROQ_API_KEY, MODEL_NAME



llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name=MODEL_NAME
)

# ---------------- LOAD KB ----------------
@st.cache_resource
def load_retriever():
    loader = TextLoader("kb/data.txt")
    documents = loader.load()

    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = splitter.split_documents(documents)

    embedding = FastEmbedEmbeddings()
    vectordb = Chroma.from_documents(docs, embedding)

    return vectordb.as_retriever(search_kwargs={"k": 3})

retriever = load_retriever()

# ---------------- FUNCTIONS ----------------

def detect_persona(query):
    prompt = PromptTemplate.from_template("""
Classify the user into:
- Technical Expert
- Frustrated User
- Business Executive

Query: {query}
Return only persona.
""")
    chain = prompt | llm
    return chain.invoke({"query": query}).content.strip()


def get_context(query):
    docs = retriever.invoke(query)
    return "\n".join([d.page_content for d in docs])


def generate_response(persona, query, context):
    prompt = PromptTemplate.from_template("""
You are a customer support assistant.

Persona: {persona}

Instructions:
- Technical Expert → detailed
- Frustrated User → empathetic
- Business Executive → concise

Context:
{context}

Query:
{query}

Generate response.
""")
    chain = prompt | llm
    return chain.invoke({
        "persona": persona,
        "query": query,
        "context": context
    }).content.strip()


def check_escalation(query, persona):
    prompt = PromptTemplate.from_template("""
Determine if this query should be escalated to a human agent.

Conditions:
- Highly frustrated user
- Critical issue
- Cannot be solved automatically

Query: {query}
Persona: {persona}

Answer only: Yes or No
"""
    )
    chain = prompt | llm
    result = chain.invoke({
        "query": query,
        "persona": persona
    }).content.strip().lower()

    return result == "yes"


# ---------------- UI ----------------

st.set_page_config(page_title="AI Support Agent", layout="wide")

st.title("Persona-Adaptive Customer Support Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input
user_input = st.chat_input("Ask your question...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # Processing
    persona = detect_persona(user_input)
    context = get_context(user_input)
    response = generate_response(persona, user_input, context)
    escalate = check_escalation(user_input, persona)
    print(f"Persona: {persona}\nContext: {context}\nResponse: {response}\nEscalate: {escalate}")

    final_response = f"""
**Persona:** {persona}

{response}
"""

    if escalate:
        final_response += "\n\n Escalation: Human agent will assist."

    st.session_state.messages.append({
        "role": "assistant",
        "content": final_response
    })

    with st.chat_message("assistant"):
        st.markdown(final_response)
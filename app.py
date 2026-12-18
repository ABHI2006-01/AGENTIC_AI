
import streamlit as st
from dotenv import load_dotenv

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Streamlit configuration
st.set_page_config(page_title="AI Agent", page_icon="🤖")

st.title("LLM-Based AI Agent")
st.write("Ask your questions!")

# Initialize Ollama model
llm = ChatOllama(
    model="llama3",
    temperature=0.7
)

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Answer clearly."),
    ("human", "{input}")
])

# Output parser
parser = StrOutputParser()

# Create chain
chain = prompt | llm | parser

# User input
user_input = st.chat_input("Enter your question...")

if user_input:

    st.write("**You:**", user_input)

    with st.spinner("Generating response..."):

        response = chain.invoke({
            "input": user_input
        })

    st.write("**AI Agent:**")
    st.write(response)

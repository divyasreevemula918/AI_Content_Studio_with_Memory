# 🚀 AI Content Studio with Memory

An AI-powered multi-platform content generation application built using LangChain, Streamlit, and open-source LLMs.

This project generates:
- ✍️ Blogs
- 💼 LinkedIn Posts
- 🎥 YouTube Scripts
- 🐦 Tweets/X Posts

The application also supports conversational memory, enabling context-aware multi-turn interactions.

---

# 🧠 Features

✅ AI Blog Generation  
✅ LinkedIn Post Generator  
✅ YouTube Script Generator  
✅ Tweet/X Content Generator  
✅ Tone-based Content Customization  
✅ Conversational Memory using LangChain  
✅ Streamlit Interactive UI  
✅ Open-source LLM Integration using ctransformers  
✅ Modular Project Structure  

---

# 🛠️ Tech Stack

- Python
- LangChain
- Streamlit
- ctransformers
- Open-source LLMs (LLaMA / Mistral)
- Hugging Face Models

---

# 📁 Project Structure

ai-content-studio/

├── app.py  
├── requirements.txt  
├── README.md  

├── models/  
│   ├── llm.py  
│   └── llama-2-7b-chat.gguf  

├── prompts/  
│   └── prompts.py  

├── generators/  
│   └── content_generator.py  

└── .env  

---

# ⚙️ Installation

## Clone Repository

git clone https://github.com/your-username/ai-content-studio.git

## Navigate to Project Folder

cd ai-content-studio

## Create Virtual Environment

### Windows

python -m venv venv  
venv\Scripts\activate

### Mac/Linux

python3 -m venv venv  
source venv/bin/activate

## Install Dependencies

pip install -r requirements.txt

---

# 📦 requirements.txt

streamlit  
langchain  
langchain-community  
ctransformers  
transformers  
sentencepiece  

---

# 📄 prompts/prompts.py

from langchain.prompts import PromptTemplate

BLOG_PROMPT = PromptTemplate(
    input_variables=["topic", "tone"],
    template="""
    Write a detailed blog post about: {topic}

    Tone: {tone}

    Include:
    - Catchy title
    - Introduction
    - Main content
    - Conclusion
    """
)

LINKEDIN_PROMPT = PromptTemplate(
    input_variables=["topic", "tone"],
    template="""
    Write a professional LinkedIn post about: {topic}

    Tone: {tone}

    Include:
    - Hook
    - Professional insights
    - Call to action
    - Relevant hashtags
    """
)

YOUTUBE_PROMPT = PromptTemplate(
    input_variables=["topic", "tone"],
    template="""
    Write a YouTube video script about: {topic}

    Tone: {tone}

    Include:
    - Intro hook
    - Main explanation
    - Outro
    - Subscribe reminder
    """
)

TWEET_PROMPT = PromptTemplate(
    input_variables=["topic", "tone"],
    template="""
    Write a viral Twitter/X post about: {topic}

    Tone: {tone}

    Keep it concise and engaging.
    Add hashtags.
    """
)

---

# 📄 models/llm.py

from langchain_community.llms import CTransformers

def load_llm():

    llm = CTransformers(
        model="models/llama-2-7b-chat.gguf",
        model_type="llama",

        config={
            "max_new_tokens": 300,
            "temperature": 0.7
        }
    )

    return llm

---

# 📄 generators/content_generator.py

from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory

from models.llm import load_llm

from prompts.prompts import (
    BLOG_PROMPT,
    LINKEDIN_PROMPT,
    YOUTUBE_PROMPT,
    TWEET_PROMPT
)

llm = load_llm()

memory = ConversationBufferMemory()

conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True
)

def generate_content(content_type, topic, tone):

    prompt_map = {
        "Blog": BLOG_PROMPT,
        "LinkedIn": LINKEDIN_PROMPT,
        "YouTube Script": YOUTUBE_PROMPT,
        "Tweet": TWEET_PROMPT
    }

    selected_prompt = prompt_map[content_type]

    final_prompt = selected_prompt.format(
        topic=topic,
        tone=tone
    )

    response = conversation.predict(
        input=final_prompt
    )

    return response

---

# 📄 app.py

import streamlit as st

from generators.content_generator import generate_content

st.set_page_config(
    page_title="AI Content Studio",
    page_icon="🚀"
)

st.title("🚀 AI Content Studio with Memory")

content_type = st.selectbox(
    "Select Content Type",
    [
        "Blog",
        "LinkedIn",
        "YouTube Script",
        "Tweet"
    ]
)

topic = st.text_input("Enter Topic")

tone = st.selectbox(
    "Select Tone",
    [
        "Professional",
        "Casual",
        "Technical",
        "Motivational"
    ]
)

if st.button("Generate"):

    with st.spinner("Generating..."):

        result = generate_content(
            content_type,
            topic,
            tone
        )

        st.success("Content Generated!")

        st.write(result)

---
# Deployement link
https://aicontentstudiowithmemory-3werhszwnhe9awuwp79jme.streamlit.app/

# Screenshots
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/0f8749d6-b42e-4b42-9701-e833cb53be82" />


# 🦙 Download LLM Model

Download GGUF/GGML models from:

https://huggingface.co/models

Example:
- Llama2 GGUF
- Mistral GGUF

Place the model inside:

models/llama-2-7b-chat.gguf

---

# ▶️ Run Application

streamlit run app.py

---

# 🧠 Memory Support

This project uses ConversationBufferMemory to maintain contextual continuity across multiple user interactions.

Example:
- Generate a blog
- Ask AI to shorten it
- Convert it into LinkedIn format
- Generate tweets from previous response

The model remembers previous conversation context.

---

# 🚀 Future Enhancements

- PDF Upload + RAG
- Voice-based Content Generation
- Multi-language Support
- AI Image Generation
- AWS Deployment
- LangGraph Integration
- Vector Database Support

---

# 💼 Resume Highlights

- Developed a multi-platform Generative AI application using LangChain and open-source LLMs.
- Implemented conversational memory for context-aware AI interactions.
- Integrated local LLM inference using ctransformers.
- Built modular prompt engineering workflows for dynamic content generation.
- Designed an interactive Streamlit-based user interface.

---

# 👩‍💻 Author

Divya

Built with ❤️ using Generative AI

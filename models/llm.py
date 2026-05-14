from langchain_community.llms import CTransformers


def load_llm():

    llm = CTransformers(
        model="TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF",

        model_file="tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf",

        model_type="llama",

        config={
            "max_new_tokens": 200,
            "temperature": 0.7
        }
    )

    return llm
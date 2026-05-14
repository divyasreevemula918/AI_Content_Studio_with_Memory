from langchain_community.llms import CTransformers

def load_llm():
    llm = CTransformers(
        model="TheBloke/Llama-2-7B-Chat-GGUF",
        model_file="llama-2-7b-chat.Q4_K_M.gguf",
        model_type="llama",
        config={
            "max_new_tokens": 256,
            "temperature": 0.7
        }
    )
    return llm
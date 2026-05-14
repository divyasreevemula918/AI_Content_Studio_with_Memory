# from langchain.chains import ConversationChain
# from langchain.memory import ConversationBufferMemory

# from models.llm import load_llm

# from prompts.prompts import (
#     BLOG_PROMPT,
#     LINKEDIN_PROMPT,
#     YOUTUBE_PROMPT,
#     TWEET_PROMPT
# )

# llm = load_llm()


# memory = ConversationBufferMemory()


# conversation = ConversationChain(
#     llm=llm,
#     memory=memory,
#     verbose=True
# )


# def generate_content(content_type, topic, tone):

#     prompt_map = {
#         "Blog": BLOG_PROMPT,
#         "LinkedIn": LINKEDIN_PROMPT,
#         "YouTube Script": YOUTUBE_PROMPT,
#         "Tweet": TWEET_PROMPT
#     }

#     selected_prompt = prompt_map[content_type]

#     final_prompt = selected_prompt.format(
#         topic=topic,
#         tone=tone
#     )

#     response = conversation.predict(
#         input=final_prompt
#     )

#     return response
from models.llm import load_llm

from prompts.prompts import (
    BLOG_PROMPT,
    LINKEDIN_PROMPT,
    YOUTUBE_PROMPT,
    TWEET_PROMPT
)

# Load LLM
llm = load_llm()

# Simple Memory
chat_history = []


def generate_content(content_type, topic, tone):

    prompt_map = {
        "Blog": BLOG_PROMPT,
        "LinkedIn Post": LINKEDIN_PROMPT,
        "YouTube Script": YOUTUBE_PROMPT,
        "Tweet": TWEET_PROMPT
    }

    # Select prompt
    selected_prompt = prompt_map[content_type]

    # Create final prompt
    final_prompt = selected_prompt.format(
        topic=topic,
        tone=tone
    )

    # Add memory context
    memory_context = "\n".join(chat_history)

    full_prompt = f"""
    Previous Conversation:
    {memory_context}

    Current Request:
    {final_prompt}
    """

    # Generate response
    response = llm(full_prompt)

    # Save memory
    chat_history.append(f"User: {topic}")
    chat_history.append(f"AI: {response}")

    return response
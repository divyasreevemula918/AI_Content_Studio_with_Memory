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
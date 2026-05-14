# from langchain.prompts import PromptTemplate


# BLOG_PROMPT = PromptTemplate(
#     input_variables=["topic", "tone"],

#     template="""
#     Write a detailed blog post about: {topic}

#     Tone: {tone}

#     Include:
#     - Catchy title
#     - Introduction
#     - Main content
#     - Conclusion
#     """
# )


# LINKEDIN_PROMPT = PromptTemplate(
#     input_variables=["topic", "tone"],

#     template="""
#     Write a professional LinkedIn post about: {topic}

#     Tone: {tone}

#     Include:
#     - Hook
#     - Professional insights
#     - Call to action
#     - Relevant hashtags
#     """
# )


# YOUTUBE_PROMPT = PromptTemplate(
#     input_variables=["topic", "tone"],

#     template="""
#     Write a YouTube video script about: {topic}

#     Tone: {tone}

#     Include:
#     - Intro hook
#     - Main explanation
#     - Outro
#     - Subscribe reminder
#     """
# )


# TWEET_PROMPT = PromptTemplate(
#     input_variables=["topic", "tone"],

#     template="""
#     Write a viral Twitter/X post about: {topic}

#     Tone: {tone}

#     Keep it concise and engaging.
#     Add hashtags.
#     """
# )
BLOG_PROMPT = """
Write a detailed blog on the topic: {topic}

Tone: {tone}

The blog should:
- Have an engaging introduction
- Explain the topic clearly
- Include examples
- End with a conclusion
"""



LINKEDIN_PROMPT = """
Write a professional LinkedIn post about: {topic}

Tone: {tone}

The post should:
- Start with a strong hook
- Be engaging and professional
- End with a call-to-action
"""



YOUTUBE_PROMPT = """
Write a YouTube video script on: {topic}

Tone: {tone}

Include:
- Introduction
- Main content
- Outro
"""



TWEET_PROMPT = """
Write a short and engaging tweet on: {topic}

Tone: {tone}

Keep it concise and impactful.
"""
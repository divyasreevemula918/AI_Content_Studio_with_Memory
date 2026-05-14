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

        st.success("Done!")

        st.write(result)
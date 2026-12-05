
import streamlit as st
import pandas as pd
from src.text_analyzer import analyze_text
from src.text_analyzer import analyze_text
from src.text_simplifier import simplify_text


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Complex Language Simplification Assistant",
    page_icon="📖",
    layout="wide"
)


# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.main-title {
    font-size: 34px;
    font-weight: bold;
    color: #2563EB;
}
.subtitle {
    color: #64748b;
    font-size: 17px;
}
.result-box {
    padding: 15px;
    border-radius: 10px;
    background-color: #f0f4ff;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    '<p class="main-title">📖 Complex Language Simplification Assistant</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Analyze sentence structure, measure readability, and simplify complex English text.</p>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- SIDEBAR ----------------

st.sidebar.title("Project Menu")

st.sidebar.info(
    "This application analyzes text using NLP-based "
    "text processing and readability metrics."
)

st.sidebar.markdown("### Features")

st.sidebar.write("1. Text Analysis")
st.sidebar.write("2. Readability Score")
st.sidebar.write("3. Sentence Analysis")
st.sidebar.write("4. Text Simplification")
st.sidebar.write("5. Before/After Comparison")


# ---------------- TEXT INPUT ----------------

st.header("Enter Your Text")

sample_text = (
    "The implementation of artificial intelligence "
    "requires extensive knowledge of computational "
    "methodologies. Students utilize various resources "
    "to comprehend complex concepts."
)

if "user_text" not in st.session_state:
    st.session_state.user_text = ""

if st.button("Load Sample Text"):
    st.session_state.user_text = sample_text

user_text = st.text_area(
    "Enter your English paragraph:",
    key="user_text",
    height=180,
    placeholder="Type or paste your complex English text here..."
)


# ---------------- ANALYZE BUTTON ----------------

if st.button("Analyze and Simplify Text", type="primary"):

    if not user_text.strip():

        st.warning("Please enter some text.")

    else:

        original_result = analyze_text(user_text)

        simplified_text = simplify_text(user_text)

        simplified_result = analyze_text(simplified_text)

        st.session_state.original_text = user_text
        st.session_state.simplified_text = simplified_text
        st.session_state.original_result = original_result
        st.session_state.simplified_result = simplified_result


# ---------------- DISPLAY RESULTS ----------------

if "original_result" in st.session_state:

    original = st.session_state.original_result
    simplified = st.session_state.simplified_result

    st.divider()

    st.header("📊 Original Text Analysis")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Words",
        original["total_words"]
    )

    col2.metric(
        "Sentences",
        original["total_sentences"]
    )

    col3.metric(
        "Syllables",
        original["total_syllables"]
    )

    col4.metric(
        "Readability Score",
        original["readability_score"]
    )

    st.subheader("Readability Result")

    st.write(
        f"**Difficulty Level:** {original['difficulty']}"
    )

    st.write(
        f"**Estimated Grade Level:** {original['grade_level']}"
    )

    st.progress(
        max(0.0, min(1.0, original["readability_score"] / 100))
    )

    st.caption(
        "Higher Flesch Reading Ease scores generally indicate easier text. "
        "The progress bar is capped between 0 and 100."
    )

    # Sentence analysis

    st.divider()

    st.header("🔍 Sentence Structure Analysis")

    st.write(
        f"Average sentence length: "
        f"{original['average_sentence_length']} words"
    )

    st.write(
        f"Average word length: "
        f"{original['average_word_length']} characters"
    )

    st.subheader("Long Sentences")

    if original["long_sentences"]:

        for sentence in original["long_sentences"]:
            st.warning(sentence)

    else:

        st.success("No sentences longer than 20 words were found.")

    st.subheader("Complex Words")

    if original["complex_words"]:

        st.write(
            ", ".join(sorted(set(original["complex_words"]), key=str.lower))
        )

    else:

        st.success("No words with three or more syllables were found.")

    # Simplification

    st.divider()

    st.header("✨ Simplified Text")

    st.info(simplified_text)

    st.subheader("Readability Comparison")

    comparison = pd.DataFrame({
        "Metric": [
            "Total Words",
            "Total Sentences",
            "Readability Score"
        ],
        "Original Text": [
            original["total_words"],
            original["total_sentences"],
            original["readability_score"]
        ],
        "Simplified Text": [
            simplified["total_words"],
            simplified["total_sentences"],
            simplified["readability_score"]
        ]
    })

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Original Readability",
        original["readability_score"]
    )

    col2.metric(
        "Simplified Readability",
        simplified["readability_score"],
        delta=round(
            simplified["readability_score"]
            - original["readability_score"],
            2
        )
    )

    st.write(
        f"**Original Level:** {original['difficulty']}"
    )

    st.write(
        f"**Simplified Level:** {simplified['difficulty']}"
    )

    # Download

    st.divider()

    st.download_button(
        label="Download Simplified Text",
        data=simplified_text,
        file_name="simplified_text.txt",
        mime="text/plain"
    )

    st.success("Text analysis completed successfully!")


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Complex Language Simplification Assistant | "
    "Developed using Python, NLP and Streamlit"
)

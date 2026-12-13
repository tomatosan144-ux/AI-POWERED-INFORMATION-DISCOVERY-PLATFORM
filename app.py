import streamlit as st
import re
from collections import Counter
from itertools import combinations

st.set_page_config(
    page_title="SignalLens",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 SignalLens")
st.subheader("Discover the opportunities hidden in information.")

st.markdown("""
SignalLens transforms fragmented information into
meaningful insights, patterns, and opportunities.
""")

# Basic stop words
STOP_WORDS = {
    "the", "and", "for", "that", "this", "with",
    "from", "are", "was", "were", "have", "has",
    "had", "not", "but", "you", "your", "its",
    "into", "about", "than", "then", "they",
    "their", "will", "would", "could", "should",
    "can", "our", "we", "it", "of", "to",
    "in", "on", "at", "is", "a", "an", "as",
    "by", "be", "or", "if", "which", "who"
}

def analyze_text(text):
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())

    keywords = [
        word for word in words
        if word not in STOP_WORDS
    ]

    return Counter(keywords)


def find_connections(documents):
    results = []

    for (i, doc1), (j, doc2) in combinations(
        enumerate(documents), 2
    ):
        words1 = set(analyze_text(doc1))
        words2 = set(analyze_text(doc2))

        common = words1.intersection(words2)

        if common:
            results.append({
                "Document 1": i + 1,
                "Document 2": j + 1,
                "Shared concepts": ", ".join(
                    sorted(common)
                )
            })

    return results


st.divider()

st.header("Information Workspace")

input_text = st.text_area(
    "Enter information to analyze",
    height=220,
    placeholder=(
        "Paste articles, research notes, "
        "business ideas, or other information here..."
    )
)

if st.button("Analyze Information", type="primary"):

    if not input_text.strip():
        st.warning("Please enter some information.")

    else:
        documents = [
            item.strip()
            for item in input_text.split("\n\n")
            if item.strip()
        ]

        with st.spinner("Analyzing information..."):

            word_counts = analyze_text(input_text)
            total_words = len(input_text.split())
            top_keywords = word_counts.most_common(10)

        st.success("Analysis completed.")

        col1, col2, col3 = st.columns(3)

        col1.metric("Documents", len(documents))
        col2.metric("Words", total_words)
        col3.metric("Unique Keywords", len(word_counts))

        st.divider()

        st.header("1. Keyword Discovery")

        if top_keywords:
            st.dataframe(
                [
                    {"Keyword": word, "Frequency": count}
                    for word, count in top_keywords
                ],
                use_container_width=True
            )

        st.header("2. Pattern Recognition")

        connections = find_connections(documents)

        if connections:
            st.dataframe(
                connections,
                use_container_width=True
            )
        else:
            st.info(
                "No significant shared keywords "
                "were identified between documents."
            )

        st.header("3. Opportunity Discovery")

        if top_keywords:
            strongest = [
                word for word, count in top_keywords[:5]
            ]

            st.markdown(
                "**Potential areas for further investigation:**"
            )

            for keyword in strongest:
                st.write(
                    f"- Investigate emerging opportunities "
                    f"related to **{keyword}**."
                )

        st.caption(
            "Note: This is an initial analytical prototype. "
            "Its findings are exploratory and require human validation."
        )

st.divider()

st.markdown(
    "SignalLens | Turning Information into Opportunity"
)

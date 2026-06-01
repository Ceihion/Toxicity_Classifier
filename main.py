import streamlit as st
from transformers import pipeline

st.set_page_config(page_title="AI Toxicity Classifier", page_icon="🛡️")
st.title("🛡️ Text Moderation")
st.subheader("Analysis of comments for toxicity and hate")


@st.cache_resource
def load_model():
    return pipeline("text-classification", model="unitary/toxic-bert", top_k=None)


with st.spinner("Loading AI model..."):
    classifier = load_model()

user_input = st.text_area("Insert text for analysis: ",
                          "Hi! I hope you will have amazing day!")

if st.button("Analysis"):
    if user_input.strip() == "":
        st.warning("Write something!")
    else:
        with st.spinner("Thinking..."):
            try:
                results = classifier(user_input)

                st.write("---")
                st.markdown("### Verdict:")

                high_toxicity_detected = False

                for item in results[0]:
                    label = item['label'].upper()
                    score = item['score'] * 100

                    if score > 10.0:
                        st.error(f"⚠️ {label}: {score:.2f}%")
                        high_toxicity_detected = True
                    else:
                        st.text(f"📊 {label}: {score:.2f}%")

                if not high_toxicity_detected:
                    st.write("---")
                    st.success("🟢 Text is clean! Safe for the community.")
                    st.balloons()

            except Exception as e:
                st.error(f"Error during analysis: {e}")
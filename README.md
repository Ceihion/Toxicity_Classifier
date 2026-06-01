#  AI Text Moderation & Toxicity Classifier

A lightweight, local web application for real-time text moderation and toxicity analysis. This project utilizes a local fine-tuned BERT transformer model to classify text into multiple subcategories of toxicity, wrapped in a clean, interactive Streamlit dashboard.

##  Features
* **100% Local Deployment:** Runs completely on your local machine using the Hugging Face `transformers` library. No external API keys or cloud credits required.
* **Multi-Label Classification:** Breaks down text into 6 distinct categories: General Toxicity, Severe Toxicity, Obscenity, Insults, Threats, and Identity Hate.
* **Intelligent Score Filtering:** Implements threshold logic (>10%) to minimize False Positives from minor conversational flags, triggering custom UI rewards (balloons!) for clean text.
* **Modern UI:** Dark-themed web application built with Streamlit.

##  Technology Stack
* **Language:** Python 3.12
* **Framework:** Streamlit
* **AI Model:** `unitary/toxic-bert` (via Hugging Face Transformers)

##  Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Ceihion/Toxicity_Classifier.git](https://github.com/YOUR_USERNAME/Toxicity_Classifier.git)
   cd Toxicity_Classifier

import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
from utils import get_recycling_advice

# Page Config
st.set_page_config(page_title="EcoSort AI", page_icon="♻️", layout="wide")

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Space+Grotesk:wght@400;500;600&display=swap');
:root {
  --bg-1: #f7f1e8;
  --bg-2: #e4f0e6;
  --accent: #1f6846;
  --accent-2: #e7a348;
  --text: #141f18;
  --muted: #3f4b44;
  --card: rgba(255, 255, 255, 0.96);
  --card-border: rgba(20, 31, 24, 0.18);
  --shadow: 0 22px 50px rgba(20, 31, 24, 0.14);
  --shadow-soft: 0 12px 30px rgba(20, 31, 24, 0.12);
}

.stApp {
  background: radial-gradient(circle at top left, var(--bg-1) 0%, var(--bg-2) 48%, #f6efe7 100%);
  color: var(--text);
}

html, body, [class*="stApp"] {
  font-family: "Space Grotesk", "Avenir", sans-serif;
}

h1, h2, h3, h4, h5 {
  font-family: "Fraunces", "Georgia", serif;
  letter-spacing: -0.02em;
}

main .block-container {
  max-width: 1100px;
  padding-top: 2.5rem;
  padding-bottom: 3rem;
}

.hero {
  display: flex;
  gap: 1.5rem;
  align-items: center;
  justify-content: space-between;
  padding: 1.8rem 2rem;
  border-radius: 24px;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.9), rgba(246, 245, 240, 0.95));
  border: 1px solid var(--card-border);
  box-shadow: var(--shadow);
  animation: floatin 0.7s ease;
}

.hero-main h1 {
  margin: 0.2rem 0 0.4rem;
  font-size: 2.7rem;
}

.hero-main p {
  margin: 0;
  color: var(--muted);
  font-size: 1.05rem;
}

.chip {
  display: inline-block;
  padding: 0.3rem 0.85rem;
  border-radius: 999px;
  font-size: 0.75rem;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--accent);
  border: 1px solid rgba(31, 104, 70, 0.35);
  background: rgba(31, 104, 70, 0.12);
  font-weight: 600;
}

.hero-side {
  display: grid;
  gap: 0.75rem;
  min-width: 180px;
}

.hero-side .stat {
  padding: 0.8rem 1rem;
  border-radius: 16px;
  background: var(--card);
  border: 1px solid var(--card-border);
  box-shadow: var(--shadow-soft);
}

.hero-side .stat span {
  display: block;
  text-transform: uppercase;
  font-size: 0.7rem;
  letter-spacing: 0.16em;
  color: var(--muted);
}

.hero-side .stat strong {
  font-size: 1.2rem;
}

.section-title {
  margin-top: 2rem;
  margin-bottom: 0.6rem;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.2em;
  color: var(--muted);
  font-weight: 600;
}

.step-card {
  padding: 1.1rem 1.2rem;
  border-radius: 18px;
  background: var(--card);
  border: 1px solid var(--card-border);
  box-shadow: var(--shadow-soft);
  min-height: 140px;
  animation: floatin 0.7s ease;
}

.step-card .step-label {
  text-transform: uppercase;
  font-size: 0.65rem;
  letter-spacing: 0.2em;
  color: var(--accent);
  font-weight: 600;
}

.step-card .step-title {
  font-size: 1.1rem;
  margin: 0.35rem 0 0.35rem;
}

.step-card p {
  margin: 0;
  color: var(--muted);
}

.result-card {
  padding: 1.2rem 1.4rem;
  border-radius: 18px;
  background: linear-gradient(135deg, rgba(31, 104, 70, 0.14), rgba(255, 255, 255, 0.95));
  border: 1px solid rgba(31, 104, 70, 0.3);
  box-shadow: var(--shadow-soft);
  animation: floatin 0.7s ease;
}

.result-name {
  font-size: 1.6rem;
  font-weight: 700;
}

.result-meta {
  color: var(--muted);
  margin-top: 0.35rem;
}

div[data-testid="stFileUploader"] {
  padding: 1rem;
  border-radius: 18px;
  border: 1px dashed rgba(31, 104, 70, 0.45);
  background: var(--card);
  box-shadow: var(--shadow-soft);
  color: var(--text);
}

div[data-testid="stFileUploader"] label {
  font-weight: 600;
}

div[data-testid="stFileUploader"] small {
  color: var(--muted);
}

div[data-testid="stFileUploader"] button {
  background: var(--accent);
  color: #ffffff;
  border: 1px solid rgba(20, 31, 24, 0.2);
  border-radius: 999px;
  padding: 0.5rem 1.1rem;
  font-weight: 600;
}

div[data-testid="stFileUploader"] button:hover {
  background: #1a5a3c;
  color: #ffffff;
}

.stButton > button {
  background: var(--accent);
  color: #ffffff;
  border: 1px solid rgba(20, 31, 24, 0.2);
  border-radius: 999px;
  padding: 0.55rem 1.2rem;
  font-weight: 600;
}

.stButton > button:hover {
  background: #1a5a3c;
  color: #ffffff;
}

div[data-testid="stImage"] {
  background: var(--card);
  padding: 0.75rem;
  border-radius: 18px;
  border: 1px solid var(--card-border);
}

div[data-testid="stImage"] img {
  border-radius: 14px;
  box-shadow: var(--shadow-soft);
}

div[data-testid="stImage"] figcaption {
  color: var(--text);
  font-weight: 500;
}

div[data-testid="stAlert"] {
  border-radius: 18px;
  border: 1px solid rgba(31, 104, 70, 0.3);
  box-shadow: var(--shadow-soft);
  color: var(--text);
}

div[data-testid="stCaptionContainer"] {
  color: var(--muted);
}

@keyframes floatin {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@media (max-width: 900px) {
  .hero {
    flex-direction: column;
    align-items: flex-start;
  }
  .hero-main h1 {
    font-size: 2.1rem;
  }
  .hero-side {
    width: 100%;
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
</style>
""",
    unsafe_allow_html=True,
)

# Load Model
@st.cache_resource
def load_model():
    model = tf.keras.models.load_model("ecosort_model.h5")
    return model


# Load Class Names
@st.cache_data
def load_classes():
    with open("classes.txt", "r") as f:
        class_names = f.read().splitlines()
    return class_names


try:
    model = load_model()
    class_names = load_classes()
except Exception:
    st.error("Model or classes.txt not found! Please run train_model.py first.")
    st.stop()

st.markdown(
    f"""
<div class="hero">
  <div class="hero-main">
    <span class="chip">AI Recycling Assistant</span>
    <h1>EcoSort AI</h1>
    <p>Upload a photo of waste and get a clear recycling plan in seconds.</p>
  </div>
  <div class="hero-side">
    <div class="stat">
      <span>Model</span>
      <strong>EcoSort v1</strong>
    </div>
    <div class="stat">
      <span>Classes</span>
      <strong>{len(class_names)}</strong>
    </div>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown('<div class="section-title">Upload your item</div>', unsafe_allow_html=True)

# Image Upload
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "png", "jpeg"])
st.caption("Supported: JPG, PNG, JPEG. Clear, well-lit photos work best.")

st.markdown('<div class="section-title">How it works</div>', unsafe_allow_html=True)
steps = st.columns(3)
with steps[0]:
    st.markdown(
        """
<div class="step-card">
  <div class="step-label">Step 1</div>
  <div class="step-title">Capture</div>
  <p>Snap a clear photo of the item with good lighting.</p>
</div>
""",
        unsafe_allow_html=True,
    )
with steps[1]:
    st.markdown(
        """
<div class="step-card">
  <div class="step-label">Step 2</div>
  <div class="step-title">Analyze</div>
  <p>The model identifies the most likely material class.</p>
</div>
""",
        unsafe_allow_html=True,
    )
with steps[2]:
    st.markdown(
        """
<div class="step-card">
  <div class="step-label">Step 3</div>
  <div class="step-title">Recycle</div>
  <p>Follow the tailored guidance for correct disposal.</p>
</div>
""",
        unsafe_allow_html=True,
    )

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    col_image, col_result = st.columns([1.1, 0.9], gap="large")
    with col_image:
        st.markdown('<div class="section-title">Preview</div>', unsafe_allow_html=True)
        st.image(image, caption="Uploaded Image", use_container_width=True)

    # Preprocess
    img = image.resize((224, 224))
    img_array = np.array(img)
    img_array = np.expand_dims(img_array, axis=0)  # Create batch axis
    img_array = img_array / 255.0  # Normalize

    # Predict
    predictions = model.predict(img_array)
    score = tf.nn.softmax(predictions[0])
    predicted_class = class_names[np.argmax(predictions)]
    confidence = 100 * np.max(score)

    # Get Advice
    advice = get_recycling_advice(predicted_class)

    with col_result:
        st.markdown('<div class="section-title">Result</div>', unsafe_allow_html=True)
        st.markdown(
            f"""
<div class="result-card">
  <div class="result-name">{predicted_class.upper()}</div>
  <div class="result-meta">Confidence: {confidence:.2f}%</div>
</div>
""",
            unsafe_allow_html=True,
        )
        st.markdown(f"### {advice['icon']} How to Recycle")
        st.success(advice["msg"])

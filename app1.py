
import streamlit as st

from src_1.stock_data_1 import get_stock_data
from src_1.indicators_1 import add_indicators
from src_1.charts_1 import create_chart
from src_1.agents_1 import analyze_stock
from src_1.llm_1 import load_llm

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="TradeMind AI",
    layout="wide"
)

st.title("📈 TradeMind AI")

# ---------------- STOCK INPUT ---------------- #

stock = st.text_input(
    "Enter NSE Stock",
    "RELIANCE.NS"
)

# ---------------- SESSION STATE ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

if "analysis" not in st.session_state:
    st.session_state.analysis = ""

# ---------------- ANALYZE BUTTON ---------------- #

if st.button("Analyze"):

    data = get_stock_data(stock)

    data = add_indicators(data)

    st.subheader("📊 Candlestick Chart")

    fig = create_chart(data)

    st.plotly_chart(fig)

    st.subheader("📋 Technical Data")

    st.dataframe(data.tail())

    st.subheader("🤖 AI Recommendation")

    result = analyze_stock(data)

    st.session_state.analysis = result

    st.write(result)

# ---------------- CHATBOT SECTION ---------------- #

st.divider()

st.header("💬 Ask AI About This Stock")

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Ask anything about this stock...")

if prompt:

    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Load LLM
    llm = load_llm()

    # Create context
    final_prompt = f"""
    You are a professional stock market AI assistant.

    Stock Analysis:
    {st.session_state.analysis}

    User Question:
    {prompt}

    Answer professionally and simply.
    """

    # AI Response
    response = llm.invoke(final_prompt)

    # Store assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(response)


import streamlit as st

st.set_page_config(
    page_title="Token Management System",
    page_icon="🎟️",
    layout="centered"
)

st.title("🎟️ Token-Based Queue Management")
st.write("Register customers and manage their service tokens.")
st.caption("FIFO: First In, First Out.")

# Initialize session state
if "queue" not in st.session_state:
    st.session_state.queue = []

if "token_number" not in st.session_state:
    st.session_state.token_number = 1

if "current_serving" not in st.session_state:
    st.session_state.current_serving = None

if "completed" not in st.session_state:
    st.session_state.completed = 0

queue = st.session_state.queue

st.divider()

# Register customer
st.subheader("➕ Register Customer")

name = st.text_input(
    "Customer Name",
    placeholder="Enter customer name..."
)

if st.button("Generate Token"):
    if name.strip():
        token = f"T{st.session_state.token_number:03d}"

        queue.append({
            "token": token,
            "name": name.strip()
        })

        st.session_state.token_number += 1

        st.success(f"Token {token} generated for {name.strip()}!")

    else:
        st.warning("Please enter a customer name.")

st.divider()

# Serve next customer
st.subheader("🎫 Service Counter")

if st.button("Call Next Token"):
    if queue:
        customer = queue.pop(0)

        st.session_state.current_serving = customer
        st.session_state.completed += 1

        st.success(
            f"Now serving {customer['token']} - "
            f"{customer['name']}"
        )
    else:
        st.warning("No customers waiting!")

# Current customer
current = st.session_state.current_serving

if current:
    st.info(
        f"Currently Serving: {current['token']} - {current['name']}"
    )
else:
    st.info("No customer is currently being served.")

st.divider()

# Dashboard
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Waiting", len(queue))

with col2:
    current = st.session_state.current_serving
    st.metric(
        "Now Serving",
        current["token"] if current else "None"
    )

with col3:
    st.metric("Completed", st.session_state.completed)

st.divider()

# Waiting queue
st.subheader("📋 Waiting Queue")

if queue:
    for index, customer in enumerate(queue, start=1):
        st.write(
            f"**{index}. {customer['token']}** — "
            f"{customer['name']}"
        )
else:
    st.info("No customers are waiting.")

st.divider()

# Clear waiting queue
if st.button("🗑️ Clear Waiting Queue"):
    st.session_state.queue.clear()
    st.success("Waiting queue cleared!")

# Reset entire system
if st.button("🔄 Reset Entire System"):
    st.session_state.queue = []
    st.session_state.token_number = 1
    st.session_state.current_serving = None
    st.session_state.completed = 0

    st.success("System reset successfully!")
    st.rerun()
    
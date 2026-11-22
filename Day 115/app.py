import streamlit as st

st.set_page_config(
    page_title="Queue Management System",
    page_icon="🎟️",
    layout="centered"
)

st.title("🎟️ Queue Management System")
st.write("Manage people waiting in a queue!")
st.caption("Queue follows FIFO: First In, First Out.")

# Initialize queue
if "queue" not in st.session_state:
    st.session_state.queue = []

queue = st.session_state.queue

st.divider()

# Queue statistics
col1, col2 = st.columns(2)

with col1:
    st.metric("People Waiting", len(queue))

with col2:
    st.metric(
        "Next Person",
        queue[0] if queue else "Nobody"
    )

st.divider()

# Add person
st.subheader("➕ Add Person")

name = st.text_input(
    "Enter person's name",
    placeholder="Enter name..."
)

if st.button("Add to Queue"):
    if name.strip():
        queue.append(name.strip())
        st.success(f"{name.strip()} added to the queue!")
    else:
        st.warning("Please enter a name.")

# Serve next person
st.subheader("🎫 Serve Person")

if st.button("Serve Next Person"):
    if queue:
        served = queue.pop(0)
        st.success(f"{served} has been served!")
    else:
        st.warning("The queue is empty!")

# Display queue
st.divider()
st.subheader("📋 Current Queue")

if queue:
    for index, person in enumerate(queue, start=1):
        st.write(f"**{index}.** {person}")

else:
    st.info("No people are currently waiting.")

# Clear queue
st.divider()

if st.button("🗑️ Clear Queue"):
    queue.clear()
    st.success("Queue cleared successfully!")

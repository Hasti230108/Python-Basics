import streamlit as st
from datetime import date, timedelta

st.set_page_config( 
    page_title="Medicine Expiry Tracker",
    page_icon="💊",
    layout="centered"
)

st.title("💊 Medicine Expiry Tracker")
st.write("Keep track of medicine expiry dates.")
st.caption("Record expiry dates and identify medicines that need attention.")

# Initialize session state
if "medicines" not in st.session_state:
    st.session_state.medicines = []

medicines = st.session_state.medicines
today = date.today()

# Add medicine
st.subheader("➕ Add Medicine")

with st.form("medicine_form"):
    name = st.text_input(
        "Medicine Name",
        placeholder="Enter medicine name..."
    )

    expiry_date = st.date_input(
        "Expiry Date",
        value=today
    )

    submitted = st.form_submit_button("Add Medicine")

    if submitted:
        if name.strip():
            medicines.append({
                "name": name.strip(),
                "expiry": expiry_date
            })
            st.success(f"{name.strip()} added successfully!")
        else:
            st.warning("Please enter a medicine name.")

st.divider()

# Categorize medicines
expired = [
    m for m in medicines
    if m["expiry"] < today
]

expiring_soon = [
    m for m in medicines
    if today <= m["expiry"] <= today + timedelta(days=30)
]

not_expiring_soon = [
    m for m in medicines
    if m["expiry"] > today + timedelta(days=30)
]

# Dashboard
st.subheader("📊 Medicine Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Medicines", len(medicines))

with col2:
    st.metric("Expired", len(expired))

with col3:
    st.metric("Expiring Soon", len(expiring_soon))

st.divider()

# Display medicine records
st.subheader("📋 Medicine Records")

if medicines:
    for index, medicine in enumerate(medicines):

        days_left = (medicine["expiry"] - today).days

        if days_left < 0:
            status = "🔴 Expired"
        elif days_left <= 30:
            status = "🟠 Expiring Soon"
        else:
            status = "🟢 Not Expiring Soon"

        col1, col2 = st.columns([4, 1])

        with col1:
            st.write(f"**{medicine['name']}**")
            st.caption(
                f"Expiry: {medicine['expiry']} | {status}"
            )

        with col2:
            if st.button("Delete", key=f"delete_{index}"):
                medicines.pop(index)
                st.rerun()

        st.divider()

else:
    st.info("No medicines added yet.")

# Expiry alerts
st.subheader("⚠️ Expiry Alerts")

if expired:
    st.error(
        f"{len(expired)} medicine record(s) have past expiry dates."
    )

if expiring_soon:
    st.warning(
        f"{len(expiring_soon)} medicine record(s) "
        "have expiry dates within the next 30 days."
    )

if not expired and not expiring_soon:
    st.success("No upcoming expiry alerts in your records.")

# Clear all records
if medicines:
    if st.button("🗑️ Clear All Records"):
        st.session_state.medicines = []
        st.rerun()

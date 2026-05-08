
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import urllib.parse

st.set_page_config(page_title="iCore - WhatsApp Demo", layout="wide")

css = """
<style>
.stApp {
    background-color: #f5f7fa;
    color: #111827;
}
[data-testid="stSidebar"] {
    background-color: #ffffff;
}
.stButton>button {
    background-color: #25D366;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 0.6rem 1.2rem;
    font-weight: bold;
}
h1, h2, h3 {
    color: #0f172a;
}
</style>
"""

st.markdown(css, unsafe_allow_html=True)

st.title("iCore – ElementFlow")
st.subheader("WhatsApp Core Collection Demo")

left, right = st.columns([1.2, 1])

with left:

    st.markdown("## Submit Core via WhatsApp")

    dealer_name = st.text_input("Garage / Dealer Name")
    mobile = st.text_input("Mobile Number")
    location = st.text_input("Location")

    product = st.selectbox(
        "Product",
        [
            "Alternator",
            "Starter Motor",
            "Turbocharger",
            "ECU",
            "Battery",
            "Gearbox",
            "Compressor"
        ]
    )

    brand = st.selectbox(
        "Brand",
        [
            "Bosch",
            "Valeo",
            "Denso",
            "Delphi",
            "Other"
        ]
    )

    year = st.number_input(
        "Year of Manufacture",
        min_value=1980,
        max_value=2035,
        value=2019
    )

    condition = st.radio(
        "Condition",
        [
            "Working",
            "Non Working"
        ]
    )

    visible_damage = st.radio(
        "Visible Damage",
        [
            "Yes",
            "No"
        ]
    )

    damage_type = st.multiselect(
        "Damage Type",
        [
            "Broken Housing",
            "Burnt",
            "Corrosion",
            "Leakage",
            "Cracked",
            "Rust"
        ]
    )

    quantity = st.number_input(
        "Quantity",
        min_value=1,
        value=1
    )

    uploaded_image = st.file_uploader(
        "Upload Core Image",
        type=["jpg", "jpeg", "png"]
    )

    message = f"""
iCore - ElementFlow Core Submission

Name: {dealer_name}
Mobile: {mobile}
Location: {location}

Product: {product}
Brand: {brand}
Year: {year}

Condition: {condition}
Visible Damage: {visible_damage}
Damage Type: {", ".join(damage_type)}

Quantity: {quantity}
"""

    st.markdown("### Generated WhatsApp Message")
    st.code(message)

    whatsapp_number = "919999999999"

    encoded_message = urllib.parse.quote(message)

    whatsapp_url = f"https://wa.me/{whatsapp_number}?text={encoded_message}"

    st.link_button("Send to WhatsApp", whatsapp_url)

with right:

    st.markdown("## Live Collection Feed")

    demo_feed = pd.DataFrame({
        "Time": ["08:32 AM", "08:35 AM", "08:38 AM", "08:41 AM"],
        "Product": ["Alternator", "ECU", "Turbocharger", "Battery"],
        "Brand": ["Bosch", "Denso", "Valeo", "Bosch"],
        "Location": ["Gurgaon", "Pune", "Chennai", "Noida"]
    })

    st.dataframe(demo_feed, use_container_width=True)

    st.markdown("## Analytics")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Cores", "125")
    c2.metric("Working", "74")
    c3.metric("Damaged", "51")

    brand_data = pd.DataFrame({
        "Brand": ["Bosch", "Valeo", "Denso", "Delphi"],
        "Count": [40, 30, 35, 20]
    })

    fig, ax = plt.subplots()

    ax.pie(
        brand_data["Count"],
        labels=brand_data["Brand"],
        autopct="%1.1f%%"
    )

    st.pyplot(fig)

    st.success("Demo WhatsApp collection network active")

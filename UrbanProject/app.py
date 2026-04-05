import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Smart Urban Analyzer", layout="centered")

# -------------------------------
# TITLE
# -------------------------------
st.title("🌍 Smart Urban Heat & Air Quality Analyzer")
st.markdown("### A Decision Support System for Environmental Monitoring")

# -------------------------------
# LOCATION INPUT
# -------------------------------
location = st.text_input("📍 Enter City Name", "Coimbatore")
st.write(f"Analyzing environmental data for: **{location}**")

# -------------------------------
# INPUT SECTION
# -------------------------------
st.subheader("📊 Enter Environmental Parameters")

temperature = st.slider("🌡 Temperature (°C)", 20, 50, 30)
aqi = st.slider("🏭 Air Quality Index (AQI)", 0, 500, 100)
green = st.slider("🌿 Green Cover (%)", 0, 100, 20)

# -------------------------------
# RISK LEVEL
# -------------------------------
st.subheader("🚨 Risk Level Analysis")

if temperature > 40 or aqi > 200:
    st.error("🔴 HIGH RISK ZONE")
elif temperature > 35 or aqi > 150:
    st.warning("🟠 MODERATE RISK ZONE")
else:
    st.success("🟢 SAFE ZONE")

# -------------------------------
# SMART SUGGESTIONS
# -------------------------------
st.subheader("💡 Smart Mitigation Suggestions")

if temperature > 35:
    st.write("🌿 Increase tree plantation to reduce heat")
    st.write("🏠 Use cool roofing materials")

if aqi > 150:
    st.write("🚗 Reduce vehicle emissions")
    st.write("🏭 Install industrial pollution filters")

if green < 30:
    st.write("🌳 Develop urban green parks")

# -------------------------------
# SCORE CALCULATION (ADVANCED)
# -------------------------------
score = 100
score -= (temperature - 25) * 1.5
score -= (aqi / 10)
score += (green * 0.5)

score = max(0, min(100, int(score)))

# -------------------------------
# SCORE DISPLAY
# -------------------------------
st.subheader("📈 Environmental Score")

st.write(f"### Score: {score}/100")

if score > 75:
    st.success("Excellent Environment ✅")
elif score > 50:
    st.warning("Moderate Condition ⚠")
else:
    st.error("Poor Environment ❌")

# -------------------------------
# DATA TABLE
# -------------------------------
st.subheader("📋 Data Summary")

data = {
    "Metric": ["Temperature (°C)", "AQI", "Green Cover (%)"],
    "Value": [temperature, aqi, green]
}

df = pd.DataFrame(data)
st.table(df)

# -------------------------------
# GRAPH
# -------------------------------
st.subheader("📊 Graphical Analysis")

fig, ax = plt.subplots()
ax.bar(["Temperature", "AQI", "Green Cover"], [temperature, aqi, green])
ax.set_title("Environmental Metrics Comparison")
ax.set_ylabel("Values")

st.pyplot(fig)

# -------------------------------
# IDEAL COMPARISON
# -------------------------------
st.subheader("⚖ Comparison with Ideal Conditions")

ideal_temp = 25
ideal_aqi = 50
ideal_green = 50

st.write(f"🌡 Temperature Difference: {temperature - ideal_temp} °C")
st.write(f"🏭 AQI Difference: {aqi - ideal_aqi}")
st.write(f"🌿 Green Cover Gap: {ideal_green - green}%")

# -------------------------------
# MAP (WOW FEATURE)
# -------------------------------
st.subheader("🗺 Location Visualization")

map_data = pd.DataFrame({
    "lat": [11.0168],   # Coimbatore coordinates
    "lon": [76.9558]
})

st.map(map_data)

# -------------------------------
# FINAL REPORT
# -------------------------------
st.subheader("📄 Generate Final Report")

if st.button("Generate Report"):

    st.success("✅ Report Generated Successfully")

    if score > 75:
        result = "Environment is Healthy"
    elif score > 50:
        result = "Moderate Environmental Condition"
    else:
        result = "Critical Environmental Condition"

    report = f"""
    Location: {location}
    
    Temperature: {temperature} °C
    AQI: {aqi}
    Green Cover: {green} %

    Environmental Score: {score}/100

    Result: {result}
    """

    st.text(report)

    st.download_button(
        "⬇ Download Report",
        report,
        file_name="environment_report.txt"
    )
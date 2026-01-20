import streamlit as st
import requests
import json

# 🎨 Page Config (Tab Title & Icon)
st.set_page_config(page_title="Astro AI Agent", page_icon="🔭", layout="centered")

# -----------------------------------------------------------------------------
# 💅 Custom CSS (To make it look like a Mobile App)
# -----------------------------------------------------------------------------
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        background-color: #ff4b4b;
        color: white;
        border-radius: 10px;
        padding: 10px;
        font-weight: bold;
    }
    .success-box {
        padding: 15px;
        background-color: #d4edda;
        color: #155724;
        border-radius: 10px;
        margin-bottom: 10px;
    }
    .info-box {
        padding: 15px;
        background-color: #cce5ff;
        color: #004085;
        border-radius: 10px;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 🏠 Header & Sidebar
# -----------------------------------------------------------------------------
st.title("🔭 Astro AI Guide Made By Krish Savani")
st.markdown("Your personal AI astrophotography assistant.")

with st.sidebar:
    st.header("⚙️ Configuration")
    st.info("Ensure your Backend Server is running at `http://127.0.0.1:8000`")

    # Debug Mode Toggle
    debug_mode = st.checkbox("Show Raw Debug Data", value=False)

# -----------------------------------------------------------------------------
# 📝 Input Form
# -----------------------------------------------------------------------------
with st.form("analysis_form"):
    col1, col2 = st.columns(2)

    with col1:
        phone_model = st.text_input("📱 Phone Model", placeholder="e.g. Galaxy S23 Ultra")

    with col2:
        target = st.text_input("✨ Target", placeholder="e.g. Moon, Jupiter, Milky Way")

    # Submit Button
    submitted = st.form_submit_button("🚀 Generate Guide")

# -----------------------------------------------------------------------------
# 🧠 Logic & Display
# -----------------------------------------------------------------------------
if submitted:
    if not phone_model or not target:
        st.error("Please enter both a Phone Model and a Target!")
    else:
        with st.spinner("🤖 AI is analyzing celestial conditions..."):
            try:
                # 1. Call the Backend API
                api_url = "http://127.0.0.1:8000/analyze"
                payload = {"phone_name": phone_model, "target": target}

                response = requests.post(api_url, json=payload)

                # 2. Handle API Errors
                if response.status_code != 200:
                    st.error(f"❌ API Error: {response.status_code}")
                    st.stop()

                data = response.json()

                if "error" in data:
                    st.error(f"⚠️ Agent Error: {data['error']}")
                    st.stop()

                # 3. Display Results Beautifully
                st.divider()

                # --- SECTION A: CAMERA SETUP ---
                st.subheader("📸 Camera Setup")

                c1, c2, c3 = st.columns(3)
                c1.metric("Lens", data.get("lens", "Unknown").capitalize())
                c2.metric("ISO", data["settings"].get("iso", "Auto"))
                c3.metric("Shutter", data["settings"].get("shutter", "Auto"))

                with st.expander("📝 View Detailed Instructions", expanded=True):
                    # We access the explanation text safely
                    explanation = data.get("explanation", {})
                    if isinstance(explanation, dict):
                        # If it's a dictionary (our new format), display the steps
                        for step in explanation.get("steps", []):
                            st.markdown(f"**{step['title']}**: {step['instruction']}")
                        st.caption(f"💡 *Tip: {explanation.get('expectation', '')}*")
                    else:
                        # Fallback for older string responses
                        st.write(explanation)

                # --- SECTION B: FINDING THE TARGET ---
                st.subheader(f"🧭 How to Find {target}")

                # Display the AI Direction Explanation
                direction_ai = data.get("direction_ai", {})
                if direction_ai.get("explanation"):
                    st.markdown(direction_ai["explanation"])
                else:
                    st.warning("No location data available.")

                # --- DEBUG SECTION ---
                if debug_mode:
                    st.divider()
                    st.caption("👨‍💻 Raw API Response")
                    st.json(data)

            except requests.exceptions.ConnectionError:
                st.error("❌ Could not connect to the Backend. Is `uvicorn` running?")
            except Exception as e:
                st.error(f"❌ An unexpected error occurred: {e}")


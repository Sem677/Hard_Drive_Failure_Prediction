import streamlit as st
import requests

st.set_page_config(page_title="Hard Drive Failure Prediction", page_icon="💾")

st.title("💾 Hard Drive Failure Prediction")
st.write("Enter the SMART attributes below to predict if the hard drive is likely to fail.")

# ── API URL ────────────────────────────────────────────────────────────────────
API_URL = "https://cosmetics-barista-startle.ngrok-free.dev/disk_failure_prediction"
def num(label, default):
    val = st.text_input(label, value=str(default))
    try:
        return float(val)
    except ValueError:
        st.error(f"'{label}' must be a number.")
        st.stop()
# ── Input fields ───────────────────────────────────────────────────────────────
st.subheader("General")
capacity_bytes = num("Capacity (bytes)", 0)

st.subheader("SMART Attributes")

col1, col2 = st.columns(2)

with col1:
    with col1:
        smart_1_normalized = num("SMART 1 Normalized", 0)
        smart_1_raw = num("SMART 1 Raw", 0)
        smart_3_normalized = num("SMART 3 Normalized", 0)
        smart_4_normalized = num("SMART 4 Normalized", 0)
        smart_4_raw = num("SMART 4 Raw", 0)
        smart_5_normalized = num("SMART 5 Normalized", 0)
        smart_7_normalized = num("SMART 7 Normalized", 0)
        smart_7_raw = num("SMART 7 Raw", 0)
        smart_9_normalized = num("SMART 9 Normalized", 0)
        smart_9_raw = num("SMART 9 Raw", 0)
        smart_10_normalized = num("SMART 10 Normalized", 0)
        smart_12_normalized = num("SMART 12 Normalized", 0)
        smart_12_raw = num("SMART 12 Raw", 0)
        smart_183_normalized = num("SMART 183 Normalized", 0)
        smart_183_raw = num("SMART 183 Raw", 0)
        smart_184_normalized = num("SMART 184 Normalized", 0)
        smart_187_normalized = num("SMART 187 Normalized", 0)
        smart_188_normalized = num("SMART 188 Normalized", 0)
        smart_189_normalized = num("SMART 189 Normalized", 0)

with col2:
    smart_189_raw = num("SMART 189 Raw", 0)
    smart_190_normalized = num("SMART 190 Normalized", 0)
    smart_190_raw = num("SMART 190 Raw", 0)
    smart_191_normalized = num("SMART 191 Normalized", 0)
    smart_192_normalized = num("SMART 192 Normalized", 0)
    smart_192_raw = num("SMART 192 Raw", 0)
    smart_193_normalized = num("SMART 193 Normalized", 0)
    smart_193_raw = num("SMART 193 Raw", 0)
    smart_194_normalized = num("SMART 194 Normalized", 0)
    smart_194_raw = num("SMART 194 Raw", 0)
    smart_197_normalized = num("SMART 197 Normalized", 0)
    smart_198_normalized = num("SMART 198 Normalized", 0)
    smart_199_normalized = num("SMART 199 Normalized", 0)
    smart_240_normalized = num("SMART 240 Normalized", 0)
    smart_240_raw = num("SMART 240 Raw", 0)
    smart_241_normalized = num("SMART 241 Normalized", 0)
    smart_241_raw = num("SMART 241 Raw", 0)
    smart_242_normalized = num("SMART 242 Normalized", 0)
    smart_242_raw = num("SMART 242 Raw", 0)

# ── Predict button ─────────────────────────────────────────────────────────────
if st.button("🔍 Predict", use_container_width=True):
    payload = {
        "capacity_bytes": capacity_bytes,
        "smart_1_normalized": smart_1_normalized, "smart_1_raw": smart_1_raw,
        "smart_3_normalized": smart_3_normalized,
        "smart_4_normalized": smart_4_normalized, "smart_4_raw": smart_4_raw,
        "smart_5_normalized": smart_5_normalized,
        "smart_7_normalized": smart_7_normalized, "smart_7_raw": smart_7_raw,
        "smart_9_normalized": smart_9_normalized, "smart_9_raw": smart_9_raw,
        "smart_10_normalized": smart_10_normalized,
        "smart_12_normalized": smart_12_normalized, "smart_12_raw": smart_12_raw,
        "smart_183_normalized": smart_183_normalized, "smart_183_raw": smart_183_raw,
        "smart_184_normalized": smart_184_normalized,
        "smart_187_normalized": smart_187_normalized,
        "smart_188_normalized": smart_188_normalized,
        "smart_189_normalized": smart_189_normalized, "smart_189_raw": smart_189_raw,
        "smart_190_normalized": smart_190_normalized, "smart_190_raw": smart_190_raw,
        "smart_191_normalized": smart_191_normalized,
        "smart_192_normalized": smart_192_normalized, "smart_192_raw": smart_192_raw,
        "smart_193_normalized": smart_193_normalized, "smart_193_raw": smart_193_raw,
        "smart_194_normalized": smart_194_normalized, "smart_194_raw": smart_194_raw,
        "smart_197_normalized": smart_197_normalized,
        "smart_198_normalized": smart_198_normalized,
        "smart_199_normalized": smart_199_normalized,
        "smart_240_normalized": smart_240_normalized, "smart_240_raw": smart_240_raw,
        "smart_241_normalized": smart_241_normalized, "smart_241_raw": smart_241_raw,
        "smart_242_normalized": smart_242_normalized, "smart_242_raw": smart_242_raw,
    }

    try:
        response = requests.post(
            API_URL,
            json=payload,
            timeout=15,
            headers={"ngrok-skip-browser-warning": "true"}
        )
        result = response.json()

        prediction = result["prediction"]
        prob = result["failure_probability"]

        st.markdown("---")
        if prediction == "Disk is Healthy":
            st.success(f"✅ **{prediction}**")
        else:
            st.error(f"⚠️ **{prediction}**")

        st.metric("Failure Probability", f"{prob * 100:.2f}%")

    except Exception as e:
        st.error(f"Could not connect to the API. Make sure your ngrok URL is running.\n\nError: {e}")
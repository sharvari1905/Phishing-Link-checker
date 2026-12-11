import streamlit as st
import requests

st.set_page_config(
    page_title="Phishing Link Checker",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ Phishing Link Checker")
st.write("Protect yourself from suspicious and phishing websites.")

st.divider()

url = st.text_input(
    "Enter Website URL",
    placeholder="https://example.com"
)

if st.button("🔍 Check URL", use_container_width=True):

    if not url.strip():
        st.warning("Please enter a URL.")

    else:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/check",
                json={"url": url.strip()},
                timeout=15
            )

            if response.status_code == 200:
                result = response.json()

                st.subheader("Detection Result")

                verdict = result.get("verdict", "Unknown")
                score = result.get("score", "N/A")

                if verdict.lower() == "suspicious":
                    st.error("⚠️ Suspicious URL detected!")
                else:
                    st.success("✅ URL appears safe.")

                st.metric("Risk Score", score)
                ml_prediction = result.get("ml_prediction", "Unavailable")

                st.subheader("AI Model Prediction")
                st.info(f"ML Prediction: {ml_prediction}")

                st.write("**Reasons:**")
                reasons = result.get("reasons", [])

                if reasons:
                    for reason in reasons:
                        st.write("•", reason)
                else:
                    st.write("No suspicious indicators found.")

            else:
                st.error(f"API Error: {response.status_code}")

        except requests.exceptions.ConnectionError:
            st.error("API is not running. Please start FastAPI first.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

st.divider()
st.caption("Phishing Link Checker | AI Engineering Project")
st.divider()

st.title("🛡️ Admin Console")
st.write("View URL checking history and detection results.")

if st.button("Refresh URL History"):
    try:
        response = requests.get(
            "http://127.0.0.1:8000/history",
            timeout=15
        )

        if response.status_code == 200:
            history_data = response.json()

            if isinstance(history_data, dict):
                history_data = history_data.get("history", [])

            if history_data:
                st.subheader("URL Checking History")
                st.json(history_data)
            else:
                st.info("No URL history records found.")
        else:
            st.error(f"API Error: {response.status_code}")

    except requests.exceptions.ConnectionError:
        st.error("FastAPI server is not running.")

    except Exception as e:
        st.error(f"Error: {e}")
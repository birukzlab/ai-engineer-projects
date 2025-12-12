# frontend/streamlit_app.py

import streamlit as st
import requests

API_URL = "http://localhost:8000"  # FastAPI URL


def main():
    st.title("Brochure Generator (Week 1)")

    st.write("Enter a company and its website to generate a brochure.")

    company_name = st.text_input("Company name", value="HuggingFace")
    url = st.text_input("Website URL", value="https://huggingface.co")

    if st.button("Generate brochure"):
        if not company_name or not url:
            st.warning("Please provide both company name and URL.")
            return

        with st.spinner("Generating brochure..."):
            try:
                resp = requests.post(
                    f"{API_URL}/generate-brochure",
                    json={"company_name": company_name, "url": url},
                    timeout=120,
                )
                resp.raise_for_status()
                data = resp.json()
                brochure_md = data.get("brochure_markdown", "")
                st.markdown(brochure_md)
            except requests.RequestException as e:
                st.error(f"API call failed: {e}")


if __name__ == "__main__":
    main()

from dotenv import load_dotenv
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Streamlit page config
st.set_page_config(
    page_title="Blood Work Analyzer",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.scroll-box {
    height: 300px;
    overflow-y: auto;
    border: 1px solid #d3d3d3;
    padding: 12px;
    border-radius: 8px;
    background-color: #fafafa;
}
</style>
""", unsafe_allow_html=True)

# Gemini Model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

# Title
st.title("🩸 Blood Work Analyzer")

# Layout
left_col, right_col = st.columns([1, 1])

with left_col:
    st.subheader("Blood Work Report")

    blood_report = st.text_area(
        label="Paste your report below",
        height=500,
        placeholder="Paste your blood work report here...",
        label_visibility="collapsed"
    )

    analyze_clicked = st.button(
        "Analyze",
        type="primary",
        use_container_width=True
    )

with right_col:
    st.subheader("Health Summary")
    health_box = st.empty()

    st.subheader("Suggested Diet Plan")
    diet_box = st.empty()

# Analyze Button Logic
if analyze_clicked:

    if not blood_report.strip():
        st.warning("Please paste a blood work report before analyzing.")

    else:
        with st.spinner("Analyzing your blood work..."):

            try:

                # Stage 1: Extract blood values
                extraction_prompt = f"""
You are a medical data extraction assistant.

From the blood report below, extract ALL test values and classify each one as:

HIGH
LOW
NORMAL

based on the reference ranges provided in the report.

Format:

- Test Name: value | Status: HIGH/LOW/NORMAL | Reference: range

Blood Report:
{blood_report}
"""

                extraction_response = llm.invoke(extraction_prompt)
                extracted_values = extraction_response.content

                # Stage 2: Generate summary and diet plan
                diet_prompt = f"""
You are a clinical nutritionist specializing in Indian dietary habits.

Based on the blood work analysis below, provide two clearly separated sections.

SECTION 1 - HEALTH SUMMARY

Write 4-5 lines explaining the patient's condition in simple non-technical language.

SECTION 2 - INDIAN DIET PLAN

Foods to Eat:
- Use practical Indian foods such as dal, roti, sabzi, rice, fruits, nuts, etc.

Foods to Avoid:
- Mention foods that may worsen the abnormal values.

Keep the response concise and practical.

Blood Work Analysis:
{extracted_values}
"""

                diet_response = llm.invoke(diet_prompt)
                full_response = diet_response.content

                # Split into sections
                if "SECTION 2" in full_response:

                    parts = full_response.split("SECTION 2")

                    health_summary = (
                        parts[0]
                        .replace("SECTION 1 - HEALTH SUMMARY", "")
                        .replace("SECTION 1", "")
                        .strip()
                    )

                    diet_plan = (
                        "SECTION 2" + parts[1]
                    ).replace(
                        "SECTION 2 - INDIAN DIET PLAN",
                        ""
                    ).replace(
                        "SECTION 2",
                        ""
                    ).strip()

                else:
                    health_summary = full_response
                    diet_plan = full_response

                # Display output
                health_box.markdown(
                    f'<div class="scroll-box">{health_summary}</div>',
                    unsafe_allow_html=True
                )

                diet_box.markdown(
                    f'<div class="scroll-box">{diet_plan}</div>',
                    unsafe_allow_html=True
                )

            except Exception as e:
                st.error(f"Error: {str(e)}")
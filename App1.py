import streamlit as st
from capex_logic import generate_capex_report_bytes

st.set_page_config(page_title="CAPEX Report Generator", layout="centered")

st.title("CAPEX SAP RAW DATA → CAPEX REPORT")
st.caption("Upload Excel having Sheet1 (raw) + Sheet2 (template). Output will be CAPEX_<DATE>.xlsx")

uploaded = st.file_uploader("Upload CAPEX SAP RAW Excel file", type=["xlsx"])

if uploaded is not None:
    st.success(f"File received: {uploaded.name}")

    if st.button("Generate Report", type="primary"):
        try:
            with st.spinner("Processing..."):
                out_bytes, out_name = generate_capex_report_bytes(uploaded.getvalue())

            st.success("Report generated successfully.")
            st.download_button(
                label="Download CAPEX Report",
                data=out_bytes,
                file_name=out_name,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )

        except KeyError as e:
            st.error(f"Missing required column or sheet: {e}")
            st.info("Ensure the Excel contains Sheet1 + Sheet2 and all required headers exactly as in your SAP raw/template.")
        except ValueError as e:
            st.error(str(e))
        except Exception as e:
            st.error("Unexpected error occurred.")
            st.exception(e)

st.markdown("---")
st.markdown(
    """
**Notes**
- Logic is kept same as your Colab script:
  - Main Docs: RE, KR
  - Deductions: RT, LD (linked by Invoice reference == main Document Number)
  - Batch Admin picked where User Name contains BATCH_ADMIN
  - Up to 3 more deductions (Deduction -2 to -4) by Posting Date + Document Number
  - Exceptions sheet created if needed
"""
)

import streamlit as st
from agent import generate_product_copy
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import cm
import tempfile
import os

# Page config
st.set_page_config(
    page_title="AI Copy Generator",
    page_icon="🚀",
    layout="centered"
)

# PDF generator function
def generate_pdf(product_name, content):
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    
    doc = SimpleDocTemplate(
        tmp.name,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    styles = getSampleStyleSheet()
    story = []
    
    # Title
    story.append(Paragraph(f"Product Copy: {product_name}", styles["Title"]))
    story.append(Spacer(1, 0.5*cm))
    
    # Content line by line
    for line in content.split("\n"):
        line = line.strip()
        if not line:
            story.append(Spacer(1, 0.3*cm))
        elif line.startswith("##"):
            heading = line.replace("##", "").strip()
            story.append(Paragraph(heading, styles["Heading2"]))
        else:
            story.append(Paragraph(line, styles["Normal"]))
    
    doc.build(story)
    return tmp.name

# Header
st.title("🚀 AI Product Copy Generator")
st.caption("Generate high-converting product copy in 10 seconds")

st.divider()

# Input fields
col1, col2 = st.columns(2)

with col1:
    product_name = st.text_input("Product Name", placeholder="Wireless Earbuds")
    features = st.text_area("Key Features", placeholder="30hr battery, waterproof, noise cancelling", height=100)

with col2:
    brand_name = st.text_input("Brand Name", placeholder="Xplore")
    audience = st.text_input("Target Audience", placeholder="Gym-goers aged 20-35")

platform = st.selectbox(
    "Platform",
    ["Shopify", "Amazon", "TikTok", "Instagram", "Daraz"]
)

st.divider()

# Generate button
if st.button("⚡ Generate Copy", use_container_width=True, type="primary"):

    if not product_name or not features or not audience or not brand_name:
        st.error("Please fill all fields!")

    else:
        with st.spinner("Generating your copy..."):
            result = generate_product_copy(
                product_name, features, audience, brand_name, platform
            )

        st.success("✅ Copy Generated!")
        st.divider()

        # Parse and display sections cleanly
        sections = result.split("##")

        for section in sections:
            if section.strip():
                lines = section.strip().split("\n")
                title = lines[0].strip()
                body = "\n".join(lines[1:]).strip()

                if "PRODUCT TITLE" in title:
                    st.subheader("🏷️ Product Title")
                    st.info(body)

                elif "PRODUCT DESCRIPTION" in title:
                    st.subheader("📝 Product Description")
                    st.write(body)

                elif "AD COPY" in title:
                    st.subheader("📣 Ad Copy Variations")
                    st.write(body)

        st.divider()

        # Download buttons row
        col1, col2 = st.columns(2)

        with col1:
            st.download_button(
                label="📥 Download TXT",
                data=result,
                file_name=f"{product_name}_copy.txt",
                mime="text/plain",
                use_container_width=True
            )

        with col2:
            pdf_path = generate_pdf(product_name, result)
            with open(pdf_path, "rb") as f:
                st.download_button(
                    label="📄 Download PDF",
                    data=f,
                    file_name=f"{product_name}_copy.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
            os.unlink(pdf_path)

        st.divider()

        # Regenerate
        if st.button("🔄 Regenerate", use_container_width=True):
            with st.spinner("Regenerating..."):
                result = generate_product_copy(
                    product_name, features, audience, brand_name, platform
                )
            st.markdown(result)
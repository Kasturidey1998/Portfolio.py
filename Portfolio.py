
import streamlit as st
from PIL import Image
st.set_page_config(page_title="Kasturi Dey | Portfolio", page_icon=":briefcase:", layout="wide")
col1, col2 = st.columns(2, gap="medium")
with col1:
    # Add your profile photo (replace 'profile.jpg' with your image file name)
    img = Image.open("profile.jpg")
    st.image(img, width=250)
    with col2:
        st.title("Kasturi Dey")
        st.subheader("Data Analytics Professional | MBA | Healthcare Background")
        st.write("Detail-oriented Data Analytics professional with 6 years in healthcare and expertise "
                 "in SQL, Python, Excel, Power BI, and MySQL. Passionate about solving"
                 " business problems using data insights.")
        # Social links
        st.markdown("[ LinkedIn](https://www.linkedin.com/in/kasturi-dey-data-science-consultant/)")
        st.markdown("[ GitHub](https://github.com/Kasturidey1998)")
        st.markdown("[kasturi.dey1998@gmail.com](mailto:kasturi.dey1998@gmail.com)")
        st.markdown("**Phone:** +91 8910867536")
        st.markdown("Chandannagar, Hooghly, India")
with open("kasturi final cv - no logo.pdf", "rb") as pdf_file:
    PDFbyte = pdf_file.read()
st.download_button(label="📄 Download My CV",
                   data=PDFbyte,
                   file_name="Kasturi_Dey_CV.pdf",
                   mime="application/pdf")
st.header("🛠️ Key Skills & Tools")
st.write("""
- **Languages:** SQL (Primary), Python (Secondary)  
- **Tools:** Excel, Power BI, MySQL, Jupyter Notebook, MS Office  
- **Tech Skills:** Data Cleaning, Data Visualization, Statistical Analysis  
- **Soft Skills:** Storytelling, Collaboration, Adaptability  
""")
st.header("Work Experience")
st.subheader("Floor Manager | North City Diagnostic Center (Dec 2020 – Feb 2024)")
st.write("""
- Oversaw high-volume operations using real-time data analysis  
- Improved resource allocation & service delivery with insights  
""")
st.subheader("Executive | AMRI Saltlake (Nov 2018 – Nov 2020)")
st.write("""
- Managed sales data collection, analysis, and reporting  
- Created data-driven presentations to support strategic decisions  
""")

st.subheader("Public Relationship Officer | Ruby General Hospital (Jan 2018 – Nov 2018)")
st.write("""
- Analyzed patient feedback to improve healthcare service quality  
- Collaborated across teams to optimize operational efficiency  
""")
st.header(" Internship")
st.subheader("Cognifyz Technologies | Business Analytics Intern")
st.write("""
- Performed exploratory data analysis with Python  
- Built charts (Seaborn, Matplotlib) to showcase insights  
- Interpreted financial behavior & investment patterns  
- Delivered actionable insights for marketing strategies  
""")
st.header("Projects")

st.subheader("Medical Education Dashboard")
st.write("""
- Analyzed 4,650 MBBS seats dataset  
- Identified regional gaps & fee disparities  
- Designed **Power BI dashboard** for decision-making  
""")

st.subheader("Labor Market Unemployment Insights")
st.write("""
- Built **Power BI platform** to track unemployment trends (2000–2020)  
- Recommended targeted upskilling strategies  
- Highlighted gender disparity challenges  
""")
st.markdown("🔗 [View My GitHub Projects](https://github.com/Kasturidey1998)")
st.header("Certifications")

st.write("""
- Machine Learning with Python – IIT Kanpur  
- Advanced Excel with Power BI – IIT Kanpur  
""")
st.header("Education")
st.write("""
- **MBA (Business Analytics & Data Science)** – BIBS, Vidyasagar University (2024 – Present)  
- **Bachelor in Hospital Management** – George Group of Colleges (2018)  
- **WBCHSE – Arts** – Binodini Girls High School (2015) – 78%  
- **WBBSE** – Binodini Girls High School (2013) – 80%  
""")
st.header("Achievements")
st.write("""
- Top 10 Finalist in GATEEWAY – BIBS  
- Top 10 Finalist in Excel Hackathon – BIBS  
- Employee of the Month – AMRI Saltlake  
""")
st.header(" Contact Me")
contact_form = """
<form action="https://formsubmit.co/kasturi.dey1998@gmail.com" method="POST">
     <input type="hidden" name="_captcha" value="false">
     <input type="text" name="name" placeholder="Your name" required>
     <input type="email" name="email" placeholder="Your email" required>
     <textarea name="message" placeholder="Your message here" required></textarea>
     <button type="submit">Send Message</button>
</form>
"""

st.markdown(contact_form, unsafe_allow_html=True)

# Custom CSS for form
st.markdown("""
<style>
form {
    display: flex;
    flex-direction: column;
}
input, textarea {
    margin: 8px 0px;
    padding: 10px;
    border-radius: 8px;
    border: 1px solid #ccc;
    width: 100%;
}
button {
    background-color: #2ecc71;
    color: white;
    border: none;
    padding: 10px;
    border-radius: 8px;
    cursor: pointer;
    font-size: 16px;
    font-weight: bold;
}
button:hover {
    background-color: #27ae60;
}
</style>
""", unsafe_allow_html=True)

# --- Footer ---
st.markdown("---")
st.write("Built with [Streamlit](https://streamlit.io/) | © 2025 Kasturi Dey")
import streamlit as st
import PyPDF2
import os
import io #for wrapping the uploaded file in a BytesIO object to read it as a binary stream
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv() 

st.set_page_config(page_title="AI Resume Critiquer", page_icon="", layout="centered")

st.title("AI Resume Critiquer")
st.markdown("Upload your resume in PDF format, and the AI will provide feedback and suggestions for improvement.")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") #for loading the OpenAI API key from environment variables

uploaded_file = st.file_uploader("Upload your resume (PDF only)", type="pdf")
job_role = st.text_input("Enter the job role you are applying for (optional)")

analyze = st.button("Analyze Resume")
    

def extract_text_from_pdf(pdf_file):  #for extracting text from the uploaded PDF file
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_text_from_file(uploaded_file):      #for extracting text from the uploaded file
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")

if analyze and uploaded_file:   
    try:
        file_content = extract_text_from_file(uploaded_file)

        if not file_content.strip():    #for checking if the extracted text is empty
            st.error("The uploaded PDF is empty or could not be read. Please upload a valid PDF file.")
            st.stop()

        prompt = f"""Please analyze this resume and provide constructive feedback. 
        Focus on the following aspects:
        1. Content clarity and impact
        2. Skills presentation
        3. Experience descriptions
        4. Specific improvements for {job_role if job_role else 'general job applications'}

        Resume content:
        {file_content}
        
        Please provide your analysis in a clear, structured format with specific recommendations."""

        client = OpenAI(api_key=OPENAI_API_KEY) #for initializing the OpenAI client with the API key 
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # Using GPT-4o-mini for analysis
            messages=[
                {"role": "system", "content": "You are an expert career coach and resume reviewer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        st.markdown("### AI Feedback and Suggestions")
        st.markdown(response.choices[0].message.content) #for displaying only one response from the AI model

    except Exception as e:  #for handling any exceptions that occur during the resume processing and analysis
        st.error(f"An error occurred while processing the resume: {str(e)}")

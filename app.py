import streamlit as st
import google.generativeai as genai
# 2 genai api intigration
genai.configure(api_key="AIzaSyC6mOLQ5WaYmXKvibdDs_dGAvK2M2p8TZg")
model=genai.GenerativeModel("gemini-2.5-flash")

# 3 build the UI
st.set_page_config(page_title="Health plan agent",page_icon="boost your energy⚡",layout="centered")
st.title("Health agent plan advisor")
st.write("get a 7 day weekly personalized health plan to workout plan and diet plan")

# 4 collect input
name=st.text_input("Enter your name")
age=st.number_input("Enter your age",min_value=18,max_value=100,step=1)
gender=st.selectbox("Gender",["Male","Female","Others"])
desease=st.text_input("Disease",placeholder="eg. cancer")
desease_level=st.selectbox("Disease level",["low","moderate","active"])
goal=st.selectbox("goal",placeholder="eg. lose weight, muscle gain, stress relief",options=["lose weight","muscle gain","stress relief"])

if st.button("generate plan"):
    if not name or not age or not gender or not desease or not goal:
        st.worning("please fill all the fields")
    else:
        with st.spinner("generating your health plan"):
            prompt=f""" 
            Create a 7 day detailed health plan for a person
            name:{name},
            age:{age},
            gender:{gender},
            disease:{desease},
            disease level:{desease_level},
            goal:{goal}
            include for each day:
            - morning, lunch, snack, and dinner diet
            -yoga or workout routine
            -a short motivational quote
            formate it neatly with each as a heading 
            """
            try:
                response=model.generate_content(prompt)
                st.success("your personalized health plan is ready")
                st.write(response.text)
            except Exception as e:
                st.error(f"an error occured:{e}")

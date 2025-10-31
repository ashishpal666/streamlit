import streamlit as st
from PIL import Image

st.title("My First Streamlit App")
st.write("Hello, world!")
st.header("This is a header")
st.subheader("This is a subheader")
st.text("This is some plain text.")
st.markdown("**This is bold text using markdown.**")
st.write("This is some additional text.")

st.success("success")
st.info("info")
st.warning("warning")
st.error("error")
exp=ZeroDivisionError("Trying to divide by zero")
st.exception(exp)

st.write("Text with line breaks:")
st.write(range(10))
img=Image.open("dragon.jpg")
st.image(img, caption="Sample Image", use_column_width=True)

#Daily routine tasks
if st.checkbox("Show Daily Routine Tasks"):
    st.write("""
    - Wake up
    - Exercise
    - Work
    - Study
    - Relax
    - Sleep
    """)

hobby = st.selectbox("Select your hobby", ["Reading", "Traveling", "Gaming", "Cooking"])
st.write("Your hobby is:", hobby)

hobbies = st.multiselect("Select your hobbies", ["Reading", "Dancing", "Gaming", "Cooking"])
st.write("Your hobbies are:", hobbies)

if st.checkbox("show/hide"):
    st.text("dekhana hai ya nhi.")

status = st.radio("Select your status", ["Single", "Married", "Complicated"])
st.write("Your status is:", status)

if st.button("Click Me"):
    st.write("Welcome to My page!")

name = st.text_input("Enter your name", "-")
st.write("Your name is:", name) 

level = st.slider("Choose your level",min_value=1, max_value=10, value=5, step=1)
st.write("Your level is:", level)


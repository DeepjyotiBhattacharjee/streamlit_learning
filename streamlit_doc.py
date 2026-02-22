import streamlit as st
import pandas as pd
import time

st.title("startup dashboard")
st.header("I am learning streamlit")
st.subheader("And I am loving it..")
st.write("this is a normal text")

st.markdown(
    """
    ### My favourite movies are :
        - Race 3
        - Batman
        - Aquaman 
    """
)

st.code("""
def foo(i):
    return i**2

x = foo(2)
""")

st.latex('x^2 + y^2 + 2 = log(z)')

df = pd.DataFrame({
    "name":["Deep","Rohit","Nitish"],
    "marks":[50,60,70],
    "package":[10,12,14]
})

st.dataframe(df)

st.metric("Revenue","Rs 3L","-3%")

st.json({
    "name":["Deep","Rohit","Nitish"],
    "marks":[50,60,70],
    "package":[10,12,14]
})

st.image("my_img.png")

st.sidebar.title("Sidebar ka title")

col1, col2 = st.columns(2)
with col1:
    st.image("my_img.png")

with col2:
    st.image("my_img.png")

st.error("Login failed")

st.success("Login successful")

st.info("This is an information")

st.warning("this is a warning")

bar = st.progress(0)

for i in range(1,101):
    time.sleep(0.01)
    bar.progress(i)

email = st.text_input("Enter email")
age = st.number_input("Enter age")
reg_date = st.date_input("Enter registration date")


email = st.text_input("Enter email")
password = st.text_input("Enter password",type="password")
gender = st.selectbox("Select gender",["male","female","others"])

btn = st.button("Login")

if btn:
    if email=="deep@gmail.com" and password == "1234":
        st.success("Login successful !")
        st.balloons()
        st.write(gender)
    else:
        st.error("Login failed")
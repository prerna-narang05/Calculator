import streamlit as st
a=st.number_input("Enter 1st any number")
b=st.number_input("Enter 2nd any number")
c=st.radio("Choose operator",['Addition','Subtract','Multiplication','Division','Exponentiation','floor_division','Modulus'])
if c=="Addition":
    st.success(f"The sum of {a} and {b} is {a+b}")
elif c=="Subtract":
    st.success(f"The difference between {a} and {b} is {a-b}")
elif c=="Multiplication":
    st.success(f"The product of {a} and {b} is {a*b}")
elif c=="Exponentiation":
    st.success(f"{a**b}")
elif c=="floor_division":
    if b!=0:
     st.success(f"{a//b}")
    else:
     st.error("Denominator must be zero")
elif c=="Modulus":
    if b!=0:
     st.success(f"{a%b}")
    else:
     st.error("denominator must b zero") 
if c=="Division":
    if b!=0:
     st.success(f" {a} and {b} is {a/b}")
    else:
     st.error("Error")
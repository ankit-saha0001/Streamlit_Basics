import streamlit as st
## Taking the product price as input
name=st.sidebar.text_input("Enter the product name")

## Putting a selectbox to select category
category=st.sidebar.selectbox("Choose the category:", ['Electronic','Digital','Grocery','Clothing','Essentials'])
## 
price=st.sidebar.number_input("Enter the Product price")

if st.sidebar.button("Add Product"):
    st.success(f"Name of the product is {name}  \n"
               f"Category of the product is {category}  \n"
               f"The {name} price is {price}  \n")

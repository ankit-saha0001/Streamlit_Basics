import streamlit as st
## input the product price
product_price=st.text_input(f"Please, Enter the product price:-")
product_price=float(product_price)
## slider to help user decide discount percent
discount=st.slider("Select the discount percent:-",0,50)
##Calculation of final price
final_price=product_price-product_price*discount/100
## Button function
if st.button("Click to find the final price"):
    ## Successfully print the option
    st.success((f"Original price:{product_price}  \n"
                f"Discount:{discount}%  \n"
                f"Final Price:{final_price}  \n"))
## Show the comparison table
if  st.button("Show the comparison table"):
    st.table({"Before" :[f"{product_price}"],"After":[f"{final_price}"]})

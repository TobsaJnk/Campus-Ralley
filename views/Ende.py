import streamlit as st
from pages import getPages 

i = 10

pg = st.navigation(pages=getPages(),position="hidden")

if pg == getPages()[i]:
    st.write("# Ende")


    if st.button("zurück"):
        st.switch_page(page=getPages()[i-1])
        pg.run()
else:
    pg.run()
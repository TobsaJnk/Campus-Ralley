import streamlit as st
from pages import getPages

i = 1

pg = st.navigation(pages=getPages(),position="hidden")

if pg == getPages()[i]:
    st.write("# Briefing")

    
    st.audio(data="media/Briefing_Audio.mp3")






    col1, col2 = st.columns(2)

    with col1:
        with st.container(horizontal_alignment="left"):
            if st.button("zurück"):
                st.switch_page(getPages()[i-1])
                pg.run()
    with col2:
        with st.container(horizontal_alignment="right"):
            if st.button("weiter"):
                st.switch_page(page=getPages()[i+1])
                pg.run()
else:
    pg.run()



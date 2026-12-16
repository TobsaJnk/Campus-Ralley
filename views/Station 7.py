import streamlit as st
from pages import getPages
from pathlib import Path

i = 8

pg = st.navigation(pages=getPages(),position="hidden")

if pg == getPages()[i]:
    st.write("# Station 7")
    if i <= st.session_state.stage:
        st.badge(f"Station {i-1} bereits abgeschlossen",color="gray")
    else:
        st.badge(f"Station {i-1} offen",color="green")
    st.progress(value=10*st.session_state.stage,text="Fortschritt")

    col1, col2 = st.columns([1,3])

    with col1:
        with st.container(horizontal_alignment="left"):
            if st.button("zurück",width="stretch",icon=":material/arrow_back:"):
                st.switch_page(getPages()[i-1])
                pg.run()
    with col2:
        with st.expander("Karte", icon=":material/map:",expanded=False):
            if st.session_state.stage >= 9:
                st.image(image="media/campus_golm_8.svg")
            else:
                st.image(image=f"media/campus_golm_{st.session_state.stage}.svg")

    #Hier beginnt der Inhalt von Station 7
    if st.button("weiter"):
        if st.session_state.stage == i-1:
            st.session_state.stage += 1
        st.switch_page(page=getPages()[i+1])
        pg.run()
        
else:
    pg.run()

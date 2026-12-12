import streamlit as st
from pages import getPages

i = 1

pg = st.navigation(pages=getPages(),position="hidden")

if pg == getPages()[i]:
    st.write("# Briefing")
    if i <= st.session_state.stage:
        st.badge("Briefing bereits abgeschlossen",color="gray")
    else:
        st.badge("Briefing offen",color="green")
    st.progress(value=10*st.session_state.stage,text="Fortschritt")

    st.audio(data="media/Briefing_Audio.mp3")

    col1, col2, col3 = st.columns([1,3,1])

    with col1:
        with st.container(horizontal_alignment="left"):
            if st.button("zurück"):
                st.switch_page(getPages()[i-1])
                pg.run()
    with col2:
        with st.expander("Karte", icon=":material/map:",expanded=True):
            if st.session_state.stage >= 9:
                st.image(image="media/campus_golm_8.svg")
            else:
                st.image(image=f"media/campus_golm_{st.session_state.stage}.svg")
    with col3:
        with st.container(horizontal_alignment="right"):
            if st.button("weiter"):
                if st.session_state.stage == i-1:
                    st.session_state.stage += 1
                st.switch_page(page=getPages()[i+1])
                pg.run()
else:
    pg.run()



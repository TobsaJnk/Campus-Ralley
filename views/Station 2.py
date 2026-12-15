import streamlit as st
from pages import getPages 

i = 3

pg = st.navigation(pages=getPages(),position="hidden")

if pg == getPages()[i]:
    st.write("# Station 2")
    if i <= st.session_state.stage:
        st.badge(f"Station {i-1} bereits abgeschlossen",color="gray")
    else:
        st.badge(f"Station {i-1} offen",color="green")
    st.progress(value=10*st.session_state.stage,text="Fortschritt")

    st.divider()
    #Hier ist der Inhalt der zweiten Station
    with st.expander("Karte", icon=":material/map:",expanded=False):
        if st.session_state.stage >= 9:
            st.image(image="media/campus_golm_8.svg")
        else:
            st.image(image=f"media/campus_golm_{st.session_state.stage}.svg")

    #Steuerungswert für die Logik des Introcontainers
    if "Station2_started" not in st.session_state:
        st.session_state.Station2_started = False

    #Introcontainer, der sich ausblendet, sobald man angekommen ist und auf den Knopf gedrückt hat.
    if not st.session_state.Station2_started:
        with st.container():
            
            st.write("""
            Wir haben ein Signal von J4-Ger am Gewächshaus des Campus Golm empfangen. Begib dich schnell dahin. Nutze die Karte, wenn du nicht weißt, wo du hin musst. 
            """)

            if st.button("Ich bin dort angekommen",type="primary"):
                st.session_state.Station2_started = True
                st.rerun()

            if not st.session_state.Station2_started:
                st.stop()

    #Ab hier beginnt die Station 2
    #Eventuell als Chatbox. 




    st.divider()

    col1, col2 = st.columns([1,3])

    with col1:
        with st.container(horizontal_alignment="left"):
            if st.button("zurück"):
                st.switch_page(getPages()[i-1])
                pg.run()
    with col2:
        with st.container(horizontal_alignment="right"):
            if st.button("weiter",use_container_width=True):
                if st.session_state.stage == i-1:
                    st.session_state.stage += 1
                st.switch_page(page=getPages()[i+1])
                pg.run()
else:
    pg.run()

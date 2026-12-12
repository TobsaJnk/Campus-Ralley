import streamlit as st
from pages import getPages

try:
    PASSWORD_HASH = hash(st.secrets["password"])
except:
    PASSWORD_HASH = hash("Test123")

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    password = st.text_input("Password", type="password")

    if st.button("Submit"):
        if hash(password) == PASSWORD_HASH:
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Falsches Passwort")

    st.stop()

pages = getPages()

pg = st.navigation(pages=pages,position="hidden")

if pg ==  pages[0]:
    st.write("# Campus Ralley")
    st.caption("Informatik")
    st.session_state.stage = 0
    st.write("### Hinweis")
    st.write("""
    Jede Station enthält einen Hinweis, der ausschließlich vor Ort gefunden, beobachtet, abgelesen oder mit der konkreten Gebäudeumgebung kombiniert werden kann. Die App prüft die Lösung und gibt erst dann die nächste Station frei.

    """)



    st.write("### Lege hier los")
    if st.button(label="Starte das Briefing",use_container_width=True,type="primary"):
        st.toast("Briefing wird geladen")
        st.switch_page(getPages()[1])
else:
    pg.run()
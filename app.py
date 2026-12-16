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

    st.write("## Einleitung:")
    st.write("""Es ist 07:43 Uhr. Euer Smartphone vibriert. Eine Nachricht erscheint:""")

    st.markdown(
    """
    <style>
      .notfall-box {
        background-color: #fde8e8;
        border-left: 4px solid #d9383a;
        border-radius: 6px;
        padding: 16px 20px;
        color: #2b2b2b;
      }
      .notfall-box p {
        margin: 0 0 12px 0;
      }
      .notfall-box p:last-child {
        margin-bottom: 0;
      }
    </style>
    """,
    unsafe_allow_html=True,
    )

    col1, col2 = st.columns([1,5])
    with col2:

        st.markdown(
            """
            <div style="
                background-color: #fde8e8;
                border-left: 4px solid #d9383a;
                border-radius: 6px;
                padding: 16px 20px;
                color: #2b2b2b;
            ">
                <p style="margin: 0 0 12px 0; font-weight: bold;">
                    NOTFALL: CODE GOLM - AGENT VERMISST. SOFORTIGE UNTERSTÜTZUNG ERFORDERLICH!
                </p>
                <p style="margin: 0;">
                    Ein Waschbär-Agent ist verschwunden. Er hatte brisante Informationen über den mysteriösen Bösewicht J4-Ger gesammelt und wurde vermutlich von ihm entführt. Ihr macht euch auf den Weg zum Campus Golm. Am Bahnhof erwartet euch Agent Raco. Er übergibt euch Zugang zur Geheimagenten-App und gibt euch ein kurzes Briefing:
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.space("medium")

    st.write("### Lege hier los")
    if st.button(label="Starte das Briefing",use_container_width=True,type="primary"):
        st.toast("Briefing wird geladen")
        st.switch_page(getPages()[1])
else:
    pg.run()
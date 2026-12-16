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
    #Startup Picture
    st.image(image="media/UniGewächshaus.jpg",caption="Gewächshaus auf dem Campus Golm")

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
    with st.container(border=True):
        chat = st.chat_message("Moosgobert", avatar="🦝",width="content")
        chat.write("J4-Ger hat mein automatisches Bewässerungssystem manipuliert!")
        chat.write("Ich bin Moosgobert und kenne mich eigentlich mit Pflanzen aus. Aber ich weiß nicht mehr, welche Pflanzen automatisch bewässert werden müssen.")
        chat.write("Könnt ihr mir mit eurem logischen Denken helfen?")
        if "chatawnser" not in st.session_state:
            st.session_state.chatawnser = False
        if not st.session_state.chatawnser:
            if st.button("Ja klar",disabled=st.session_state.chatawnser):
                st.session_state.chatawnser = True

            else:
                st.stop()
        chat2 = st.chat_message("human",avatar="user",width="content")
        chat2.write("Ja klar")
        chat3 = st.chat_message("Moosgobert", avatar="🦝",width="content")
        chat3.write("Perfekt. Dann lass uns loslegen und ich sage dir, was du wissen willst")
    
    #st.write("J4-Ger hat mein automatisches Bewässerungssystem manipuliert! Ich bin Moosgobert und kenne mich eigentlich mit Pflanzen aus. Aber ich weiß nicht mehr, welche Pflanzen automatisch bewässert werden müssen. Könnt ihr mir mit eurem logischen Denken helfen?")
    #st.space("medium")
    st.write("### Logik im Gewächshaus.")
    st.write("In der **formalen Logik** ist eine Aussage ein Satz, der entweder **WAHR** oder **FALSCH** ist. Aus gegebenen Aussagen lassen sich weitere Aussagen folgern.")

    with st.expander("Wahre Aussagen",expanded=True):
        st.write("**Im Gewächshaus gelten folgende WAHRE Aussagen:**")
        st.write("* Alle Farne benötigen viel Wasser.")
        st.write("* Alle Blumen, die rot Blühen, benötigen viel Wasser.")
        st.write("* Alle Pflanzen, die viel Wasser benötigen, werden vom automatischen Bewässerungssystem versorgt.")

    st.space("small")
    st.write("Nun entschiede anhand deines Wissens über das Bewässerungssystems, was die wahren Aussagen sind.")

    texts = {
        1:"Alle Pflanzen, die automatisch bewässert werden, sind Farne oder Blumen.",
        2:"Der Farn in Pflanzbereich B wird automatisch bewässert.",
        3:"Alle rot blühenden Blumen, werden automatisch bewässert.",
        4:"Alle Pflanzen, die viel Wasser benötigen sind Farne.",
    }

    for j in range(4):
        col1, col2 = st.columns([1,3])
        with col1:
            st.checkbox(label="",key=f"Checkbox_{j}")
        with col2:
            st.write(texts[j+1])

    #Unbedingt die Aufgabe korrekt machen!!!
    def check() -> bool:
        "Hier werden die Checkboxen aus der Aufgabe überprüft."
        return (
            st.session_state.Checkbox_0 == False
            and st.session_state.Checkbox_1 == True
            and st.session_state.Checkbox_2 == True
            and st.session_state.Checkbox_3 == False
            )

    #Hier findet die Überprüfung statt.
    if "Station2_completed" not in st.session_state:
        st.session_state.Station2_completed = False

    if not st.session_state.Station2_completed:
        if st.button("Prüfen"):
            if check():
                st.session_state.Station2_completed = True
                st.rerun()
            else:
                st.warning("Lies dir die Aussagen nochmal genau durch.")
        st.stop()

    st.success("Ja das hast du sehr gut gemacht!")

    st.write("Also nun zu J4-Ger. Nachdem er alles verwüstet hat, ist er gegenüber zur GoFit Sporthalle gegangen. Vielleicht solltest du dort deine Suche fortsetzen.")

    st.divider()

    with st.container(horizontal_alignment="right"):
        if st.button("weiter",width="stretch",type="primary"):
            if st.session_state.stage == i-1:
                st.session_state.stage += 1
            st.switch_page(page=getPages()[i+1])
            pg.run()
else:
    pg.run()

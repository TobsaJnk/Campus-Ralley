import streamlit as st
from pages import getPages 

i = 2

pg = st.navigation(pages=getPages(),position="hidden")

if pg == getPages()[i]:
    #Hier sind die Inhalte der Station 1
    st.write("# Station 1")
    #Hier wird fest gelegt, ob die Stationen abgeschlossen sind oder noch offen sind.
    if i <= st.session_state.stage:
        st.badge(f"Station {i-1} bereits abgeschlossen",color="gray")
    else:
        st.badge(f"Station {i-1} offen",color="green")
    #Fortschrittsbalken 
    st.progress(value=10*st.session_state.stage,text="Fortschritt")
    st.divider()

    #Karte der Stationen (bleibt immer auf dem aktuellsten Stand)
    col1, col2 = st.columns([1,3])
    with col1:
        with st.container(horizontal_alignment="left"):
            if st.button("zurück", width="stretch",icon=":material/arrow_back:"):
                st.switch_page(getPages()[i-1])
                pg.run()
    with col2:
        with st.expander("Karte", icon=":material/map:",expanded=False):
            if st.session_state.stage >= 9:
                st.image(image="media/campus_golm_8.svg")
            else:
                st.image(image=f"media/campus_golm_{st.session_state.stage}.svg")

    #Hier entstehen die Inhalte für die Station 1
    st.image(image="media/UniBibGolm.jpg",use_container_width=True,caption="Bibliothek des Campus Golm")
    st.write("""
    Der Waschbär hat als Code für den Safe in dem er die Informationen über J4-Ger versteckt, die **ISBN** eines Buches gewählt. 
    Wir müssen diese Informationen finden, um J4-Ger zuvorzukommen.

    Das Buch mit der ISBN hatte ich selbst auch schon benutzt, aber ich konnte mir diese 13 Ziffern nicht merken. Wir müssen das Buch finden! Du musst für die Datenbankabfrage die Infromationen in die richtig einfügen.
    Ich weiß noch, dass es sich um ein **Didaktik** Buch von **Schwill**, des Verlages **Spektrum, Akademischer Verlag** handelte. Es müsste im Jahr **2011** oder **2010**
    erschienen sein. Seid schnell, wir müssen den Waschbäre retten und die Informationen gegen J4-Ger beschaffen.
    """)

    st.write("### Wähle die richtigen Informationen aus:")


    def checksolutions() -> bool:
        "Diese Funktion überprüft die Eingaben in der Form, und überprüft, ob diese richtig sind."
        return (st.session_state.Selectbox_0 == "Ort"
                 and st.session_state.Selectbox_1 == "Buch" 
                 and st.session_state.Selectbox_2 == "Schwill" 
                 and st.session_state.Selectbox_3 == "Springer, Akademischer Verlag"
                 and ((st.session_state.Selectbox_4 == "2010" and st.session_state.Selectbox_5 == "2011") or (st.session_state.Selectbox_4 == "2011" and st.session_state.Selectbox_5 == "2010"))
                 and st.session_state.Textbox_1 == "Didaktik")

    #Das sind die Auswahlmöglichkeit für die jeweiligen Lücken. Der Key ist die korrospondierende Lücke im Text.
    selections = {
        1:["Buchtitel","Jahr","Ort"],#Optionen für die erste Lücke
        2:["Zeitschrift","Buch","Online-Artikel","Interview"],#Zweite Lücke
        3:["Schwill","Schubert","Göthe","Schiller"],#Dritte Lücke
        4:["Spektrum","Cornelsen","Springer, Akademischer Verlag","Springer"],#Vierte Lücke
        5:["2001","2010","1996","2011","2021"]#Fünfte und Sechste Lücke
    }

    #Hier sind die Texte für die Lücken angeben. Diese können nach belieben angepasst werden. Sie symbolisieren eine Datenbankabfrage auf Deutsch. 
    texts = {
        1:"GESUCHTE_INFORMATION",
        2:"VON",
        3:"KRITERIEN Autor =",
        4:"UND Verlag =",
        5:"",#Duo Selection 
        6:"UND Titel ÄHNLICH "
    }

    #Hier wird der Lückentext erstellt. es sind jeweils zwei Spalten. Eine Textspalte mir den Texten aus texts und der anderen für die Auswahlmöglichkeiten aus selections. 
    #Ausnahmen sind die 5. und 6. Spalte. Die 5. Spalte brauchte mehr Spalten, damit die ODER-Verknüpfung sichtbarer ist. Die 6. Spalte hat eine freie Texteingabe. Kann aber auch abgeändert werden zu einer Selectbox.
    with st.container(key="Station1",border=True):
        for i in range(6):
            if i < 4:
                col1,col2 = st.columns([1,2],vertical_alignment="bottom")
                with col1:
                    st.markdown(texts[i+1],text_alignment="right")
                with col2:
                    st.selectbox(label=texts[i+1],options=selections[i+1],index=None,placeholder="Auswählen",key=f"Selectbox_{i}",label_visibility="hidden")
            elif i == 4:
                col1,col2,col3,col4,col5 = st.columns([1,2,1,2,0.25],vertical_alignment="bottom")
                with col1:
                    st.markdown("UND ( Jahr =")
                with col2:
                    st.selectbox(label="Jahr1",options=selections[i+1],label_visibility="hidden",index=None,placeholder="Auswählen",key="Selectbox_4")
                with col3:
                    st.markdown("ODER Jahr =",text_alignment="center")
                with col4:
                    st.selectbox(label="Jahr2",options=selections[i+1],label_visibility="hidden",index=None,placeholder="Auswählen",key="Selectbox_5")
                with col5:
                    st.markdown(")")
            else:
                col1,col2 = st.columns([1,2],vertical_alignment="bottom")
                with col1:
                    st.markdown(texts[i+1],text_alignment="right")
                with col2:
                    st.text_input(label=texts[i+1],label_visibility="hidden",placeholder="Schreiben",key="Textbox_1")

        #Pürfen, ob die ausgewählten Lösungen korrekt sind. Feedback ob erfolgreich und nicht erfolgreich war.
        if "station1_section" not in st.session_state:
            st.session_state.station1_section = False

        if not st.session_state.station1_section:

            if st.button("Prüfen"):
                if checksolutions():
                    #Prüfung erfolgreich => Richtige Eingabe
                    st.session_state.station1_section = True
                    
                    st.rerun()
                else:
                    #Prüfung nicht erfolgreich => Falsche Eingabe
                    st.warning("Nein unter diesem Eintrag habe ich es nicht gefunden. Hast du alles richtig eingegeben?")

            st.stop()

    #Hier geht das Spiel weiter, nachdem man die Auswahl darüber richtig war. 
    st.success("Ja ich habe es gefunden. Schnell gehe dort hin und gib mir die ISBN durch!")

    #Hier der Link zur Position des Buches. Dort müssen die Studis schnell hin, um das Buch zu finden, damit die ISBN eingegeben werden kann.
    st.link_button(label="Zeige mir wo das Buch liegt.",url='https://uni-potsdam.mapongo.de/viewer?p=1&b=1&f=2&l=47&lang=de&s=SR%20910%20SCHUB&c2=2000',width="stretch")
    ISBN = st.text_input(label="Gib hier die ISBN des Buches ein:")

    #Prüfen ob die ISBN richtig war. 
    if "station1_completed" not in st.session_state:
        st.session_state.station1_completed = False

    if ISBN == "" and not st.session_state.station1_completed:
        st.stop()
    
    if not st.session_state.station1_completed:
    
        if ISBN == "9783827426529":
            st.session_state.station1_completed = True
        else:
            st.warning("Nein, diese ISBN habe ich noch nie gesehen.")
            st.stop()

    #Hier wird die Story fortgesetzt, nachdem die ISBN richtig eingegeben wurde
    st.success("Perfekt!")

    st.write("Wir müssen weiter. Ich habe neue Informationen zu dem verlorenen Agenten. Klicke unten auf Weiter um fortzufahren.")
        
    st.divider()

    #Zurück und Weiterknopf mit Karte
    i=2
    if st.button("weiter",type="primary",use_container_width=True):
        if st.session_state.stage == i-1:
            st.session_state.stage += 1
        st.switch_page(page=getPages()[i+1])
        pg.run()
else:
    pg.run()

import streamlit as st

def getPages():
    return [home,briefing,station1,station2,station3,station4,station5,station6,station7,station8,ende]


home = st.Page(
    page="app.py",
    title="Campus Ralley | Hinweise"
)

briefing = st.Page(
    page="views/briefing.py",
    title="Briefing"
)

station1 = st.Page(
    page="views/Station 1.py",
    title="Campus Ralley | Station 1",
)

station2 = st.Page(
    page="views/Station 2.py",
    title="Campus Ralley | Station 2",
)

station3 = st.Page(
    page="views/Station 3.py",
    title="Campus Ralley | Station 3",
)

station4 = st.Page(
    page="views/Station 4.py",
    title="Campus Ralley | Station 4",
)

station5 = st.Page(
    page="views/Station 5.py",
    title="Campus Ralley | Station 5",
)

station6 = st.Page(
    page="views/Station 6.py",
    title="Campus Ralley | Station 6",
)

station7 = st.Page(
    page="views/Station 7.py",
    title="Campus Ralley | Station 7",
)

station8 = st.Page(
    page="views/Station 8.py",
    title="Campus Ralley | Station 8",
)

ende = st.Page(
    page="views/Ende.py",
    title="Campus Ralley | Ende"
)
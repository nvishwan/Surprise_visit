import streamlit as st

st.set_page_config(page_title="I'm Sorry ❤️", page_icon="❤️")

if "step" not in st.session_state:
    st.session_state.step = "apology"
if "no_count" not in st.session_state:
    st.session_state.no_count = 0
if "no_msg" not in st.session_state:
    st.session_state.no_msg = ""

no_messages = [
    ("Still no? 😢", "Okay okay... but my heart is crying right now 😭"),
    ("Really?? 😱", "Even my inner soul thinks you should forgive me.\nAnd it judges everyone."),
    ("Come onnnn 🥺", "I googled 'how to be better' and got 4,20,000 results. I read all of them. 📚"),
    ("PLEASE 😩", "I tried to stay mad at myself but even I felt bad for me. 😔"),
    ("Last chance... 😏", "Fine. I'm going on the trip alone.\nTo a place with no good food or views.\nTo suffer. For you. 🌵"),
    ("Okay you win 🏳️", "I give up trying to be funny.\nJust know I'm really truly sorry. ❤️\n...now please click Yes 👉"),
]

# --- Apology Screen ---
if st.session_state.step == "apology":
    st.markdown("<h2 style='text-align:center'>I'm Sorry ❤️</h2>", unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center; font-size:18px'>I messed up. I know it.<br>"
        "Even my WiFi feels disconnected without you. 📶💔<br><br>"
        "Will you forgive me? ❤️</p>",
        unsafe_allow_html=True,
    )

    if st.session_state.no_msg:
        st.info(st.session_state.no_msg)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Yes 😊", use_container_width=True):
            st.session_state.step = "trip"
            st.session_state.no_msg = ""
            st.rerun()
    with col2:
        if st.button("Not yet 😔", use_container_width=True):
            idx = min(st.session_state.no_count, len(no_messages) - 1)
            title, msg = no_messages[idx]
            st.session_state.no_msg = f"**{title}**\n\n{msg}"
            st.session_state.no_count += 1
            st.rerun()

# --- Trip Selection Screen ---
elif st.session_state.step == "trip":
    st.markdown("<h2 style='text-align:center'>Let me make it up to you 💕</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-size:18px'>Pick our trip:</p>", unsafe_allow_html=True)

    trips = ["Mount Abu 🏞️", "Mussoorie 🌄", "Goa 🏖️", "Diu & Daman 🌊"]
    for trip in trips:
        if st.button(trip, use_container_width=True):
            st.session_state.step = "confirmed"
            st.session_state.chosen_trip = trip
            st.rerun()

# --- Confirmation Screen ---
elif st.session_state.step == "confirmed":
    trip = st.session_state.chosen_trip
    st.markdown(
        f"<h2 style='text-align:center'>Yay ❤️</h2>"
        f"<p style='text-align:center; font-size:20px'>Trip to <b>{trip}</b> it is!<br>I love you ❤️</p>",
        unsafe_allow_html=True,
    )

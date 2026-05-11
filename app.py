import streamlit as st
from logic import main, get_buttons, get_header

# Настройка страницы
st.set_page_config(
    page_title="🐱 Котик Фантик",
    page_icon="🐱",
    layout="centered"
)

# ---------- СЧЁТЧИК СЧАСТЬЯ ----------
if "happiness" not in st.session_state:
    st.session_state.happiness = 50

# ---------- ЗАГОЛОВОК ----------
header = get_header()
st.title(header["title"])
st.write(header["question"])

# ---------- ПОЛОСКА СЧАСТЬЯ ----------
st.subheader(f"😻 Счастье Фантика: {st.session_state.happiness}/100")
st.progress(st.session_state.happiness / 100)

# ---------- КНОПКИ ----------
buttons = get_buttons()
cols = st.columns(len(buttons))
pressed = {}

for i, btn in enumerate(buttons):
    with cols[i]:
        pressed[btn["key"]] = st.button(btn["label"], key=btn["key"])

# ---------- ЛОГИКА ----------
answer, change = main(pressed)

# ---------- ОБНОВЛЯЕМ СЧАСТЬЕ ----------
if answer:
    st.session_state.happiness += change
    if st.session_state.happiness > 100:
        st.session_state.happiness = 100
    if st.session_state.happiness < 0:
        st.session_state.happiness = 0

    st.success(answer + f" (счастье +{change})")

# ---------- МИЛЫЙ КОТИК ПРИ 100% СЧАСТЬЯ ----------
if st.session_state.happiness >= 100:
    st.balloons()
    st.image("https://upload.wikimedia.org/wikipedia/commons/4/4d/Cat_November_2010-1a.jpg",
             caption="🐱 Фантик очень счастлив! Мяу! 💕", width=300)
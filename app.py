import streamlit as st

# Настройка страницы
st.set_page_config(
    page_title="Котик Фантик",
    page_icon="🐱",
    layout="centered"
)

# Заголовок
st.title("🐱 Твой котик Фантик")
st.write("Фантик смотрит на тебя и мяукает...")

# Описание
st.subheader("Что ему нужно?")

# Создаем кнопки для выбора
col1, col2, col3 = st.columns(3)

with col1:
    btn_eat = st.button("🍽️ Поесть")
with col2:
    btn_pet = st.button("✋ Погладить")
with col3:
    btn_sleep = st.button("😴 Спать")

# Обработка выбора
if btn_eat:
    st.success("🍣 Фантик съел рыбу и довольно урчит! +5 счастья 😻")
    st.balloons()
elif btn_pet:
    st.success("😊 Фантик мурлычет и трётся о ногу. Ему очень приятно! 💕")
    st.balloons()
elif btn_sleep:
    st.info("🚪 Ты открыла дверь. Фантик вышел... и через минуту вернулся. Ему просто хотелось внимания! 🙄")
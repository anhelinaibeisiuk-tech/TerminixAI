import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Terminix AI 2.5", page_icon="⚡")
st.title("⚡ Terminix: Gemini 2.5 Flash Speed")

api_key = st.sidebar.text_input("Введіть Google API Key", type="password")

if api_key:
    try:
        genai.configure(api_key=api_key)

        # ВИКОРИСТОВУЄМО ВЕРСІЮ 2.5 FLASH
        model = genai.GenerativeModel('gemini-2.5-flash')

        text_input = st.text_area("Вставте текст для миттєвого аналізу:", height=150)

        if st.button("Пояснити зараз"):
            if text_input:
                with st.spinner('Gemini 2.5 Flash генерує відповідь...'):
                    # Формуємо запит
                    response = model.generate_content(f"Поясни максимально просто: {text_input}")
                    st.success("Виконано на базі Gemini 2.5!")
                    st.markdown("---")
                    st.markdown(response.text)
            else:
                st.warning("Введіть текст.")
    except Exception as e:
        st.error(f"Помилка API: {e}")
        st.info("Перевірте, чи активовано доступ до Gemini 2.5 у вашому Google Cloud Console.")
else:
    st.info("Вставте API Key у бокову панель.")
# Nexus Infinity AI

Bilingual (বাংলা / Banglish / English) Streamlit AI assistant powered by Gemini (`google-genai`).

## Online Deploy (Streamlit Community Cloud — PC chara phone thekei!)

1. Ei repo ta GitHub-e thakle [share.streamlit.io](https://share.streamlit.io)-te giye **Sign in with GitHub** korun.
2. **Create app** -> ei GitHub repo ta select korun.
3. **Main file path:** `app.py`
4. **Deploy** button-e click korun.
5. App ready hole:
   - **Option 1 (easy):** App open kore left sidebar-er **Gemini API Key** box-e apnar key paste korun.
   - **Option 2 (permanent):** Streamlit Cloud dashboard -> **Settings -> Secrets**-e giye eta add korun:
     ```toml
     GEMINI_API_KEY = "your_gemini_api_key_here"
     ```
6. Google AI Studio (`aistudio.google.com`) theke free Gemini API key pawa jay.

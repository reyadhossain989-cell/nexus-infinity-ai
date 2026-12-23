"""Internationalization (i18n) and browser/region language detection for Nexus Infinity AI."""

from __future__ import annotations

LANGUAGES: dict[str, str] = {
    "en": "English",
    "bn": "বাংলা",
    "hi": "हिन्दी",
    "ta": "தமிழ்",
    "ur": "اردو",
    "ar": "العربية",
    "es": "Español",
    "fr": "Français",
}

REGION_TAG_TO_LANG: dict[str, str] = {
    "bd": "bn",
    "in": "hi",
    "pk": "ur",
    "sa": "ar",
    "ae": "ar",
    "eg": "ar",
    "qa": "ar",
    "kw": "ar",
    "es": "es",
    "mx": "es",
    "ar": "es",
    "co": "es",
    "fr": "fr",
}

REGION_TZ_TO_LANG: dict[str, str] = {
    "Asia/Dhaka": "bn",
    "Asia/Kolkata": "hi",
    "Asia/Calcutta": "hi",
    "Asia/Karachi": "ur",
    "Asia/Riyadh": "ar",
    "Asia/Dubai": "ar",
    "Asia/Qatar": "ar",
    "Asia/Kuwait": "ar",
    "Asia/Bahrain": "ar",
    "Asia/Muscat": "ar",
    "Africa/Cairo": "ar",
    "Asia/Baghdad": "ar",
    "Asia/Amman": "ar",
    "Europe/Madrid": "es",
    "America/Mexico_City": "es",
    "America/Bogota": "es",
    "America/Lima": "es",
    "America/Santiago": "es",
    "America/Argentina/Buenos_Aires": "es",
    "Europe/Paris": "fr",
}

TRANSLATIONS: dict[str, dict] = {
    "en": {
        "name": "English",
        "rtl": False,
        "subtitle": "Ask anything in any language — text, voice, image, or file",
        "language_label": "🌐 Language",
        "auto_label": "Auto",
        "settings_header": "⚡ Settings",
        "api_key_label": "Gemini API Key",
        "api_key_help": "Leave blank if GEMINI_API_KEY is already set in .env or Streamlit Secrets.",
        "api_key_missing": "Add your Gemini API key in the sidebar (or set GEMINI_API_KEY in .env / Secrets) to start.",
        "voice_label": "🎙️ Speak with voice",
        "voice_send": "Send voice",
        "chat_placeholder": "Type a message or attach an image/file...",
        "file_fallback_prompt": "Please review this file and give a concise summary.",
        "voice_fallback_prompt": "Listen to my voice message and respond or complete the request.",
        "mode_label": "Mode",
        "modes": {
            "chat": "💬 Chat",
            "summarize": "📝 Summarize",
            "rewrite": "✍️ Rewrite",
            "brainstorm": "💡 Brainstorm",
        },
        "tone_label": "Tone",
        "web_label": "🌐 Web search",
        "web_help": "When enabled, notes, tasks, and memory won't be saved.",
        "model_label": "Model",
        "thinking_label": "Thinking level",
        "persona_label": "Persona",
        "system_prompt_label": "System instructions",
        "clear_chat": "🗑️ Clear chat",
        "download_chat": "⬇️ Download chat",
        "tasks_label": "✅ Tasks & reminders",
        "calendar_btn": "📅 Add to Calendar",
        "notes_label": "🗒️ Notes",
        "memory_label": "🧠 Memory",
        "delete_all": "Clear all",
        "thinking_spinner": "Thinking...",
        "error_prefix": "Could not fetch a reply. Please try again.",
        "empty_reply": "No response came back. Try rephrasing your prompt.",
        "starters": [
            ("💡 Project ideas", "Give me 3 unique project ideas using Python and Gemini API."),
            ("🎤 IELTS tips", "Give me 3 quick tips to improve my IELTS Speaking fluency."),
            ("🧠 Explain concept", "Explain how API rate limits work in simple words."),
        ],
        "default_system_prompt": (
            "You are Nexus Infinity AI, a helpful multilingual assistant. "
            "Match the user's language naturally (English, Bangla, Hindi, Tamil, Urdu, Arabic, Spanish, French, etc.). "
            "Keep explanations clear, structured, and concise."
        ),
    },
    "bn": {
        "name": "বাংলা",
        "rtl": False,
        "subtitle": "বাংলা, Banglish বা English, যেভাবে খুশি জিজ্ঞেস করো",
        "language_label": "🌐 ভাষা",
        "auto_label": "Auto",
        "settings_header": "⚡ সেটিংস",
        "api_key_label": "Gemini API Key",
        "api_key_help": ".env ফাইল বা Streamlit Secrets-এ GEMINI_API_KEY থাকলে এটা খালি রাখো।",
        "api_key_missing": "শুরু করতে sidebar-এ Gemini API key দাও, অথবা .env / Secrets-এ GEMINI_API_KEY রাখো।",
        "voice_label": "🎙️ ভয়েসে বলো",
        "voice_send": "ভয়েস পাঠাও",
        "chat_placeholder": "লেখো অথবা ছবি/ফাইল দাও...",
        "file_fallback_prompt": "এই ফাইলটা দেখে সংক্ষেপে বলো।",
        "voice_fallback_prompt": "আমার ভয়েস মেসেজটা শুনে উত্তর দাও বা কাজটা করো।",
        "mode_label": "কাজের ধরন",
        "modes": {
            "chat": "💬 Chat",
            "summarize": "📝 Summarize",
            "rewrite": "✍️ Rewrite",
            "brainstorm": "💡 Brainstorm",
        },
        "tone_label": "Tone",
        "web_label": "🌐 Web search",
        "web_help": "চালু থাকলে নোট, টাস্ক ও মেমোরি সেভ হবে না।",
        "model_label": "Model",
        "thinking_label": "Thinking level",
        "persona_label": "Persona",
        "system_prompt_label": "System instructions",
        "clear_chat": "🗑️ Clear chat",
        "download_chat": "⬇️ Download chat",
        "tasks_label": "✅ Tasks ও reminders",
        "calendar_btn": "📅 Calendar-এ যোগ করো",
        "notes_label": "🗒️ Notes",
        "memory_label": "🧠 Memory",
        "delete_all": "সব মুছো",
        "thinking_spinner": "ভাবছি...",
        "error_prefix": "উত্তর আনা যায়নি। আবার চেষ্টা করো।",
        "empty_reply": "কোনো উত্তর আসেনি। প্রশ্নটা একটু বদলে আবার পাঠাও।",
        "starters": [
            ("💡 প্রজেক্ট আইডিয়া", "আমাকে Streamlit ও Gemini API দিয়ে ৩টা ইউনিক প্রজেক্ট আইডিয়া দাও।"),
            ("🎤 IELTS tips", "Give me 3 quick tips to improve my IELTS Speaking fluency."),
            ("🧠 Concept বোঝাও", "Explain how API rate limits work in simple Banglish."),
        ],
        "default_system_prompt": (
            "You are Nexus Infinity AI, a bilingual Bangla-English assistant. "
            "Match the user's language naturally (Bangla, Banglish, or English). "
            "Keep explanations clear, structured, and concise."
        ),
    },
    "hi": {
        "name": "हिन्दी",
        "rtl": False,
        "subtitle": "हिन्दी, Hinglish या English — जैसे चाहें पूछें",
        "language_label": "🌐 भाषा",
        "auto_label": "Auto",
        "settings_header": "⚡ सेटिंग्स",
        "api_key_label": "Gemini API Key",
        "api_key_help": "यदि GEMINI_API_KEY .env या Secrets में सेट है तो इसे खाली छोड़ दें।",
        "api_key_missing": "शुरू करने के लिए sidebar में Gemini API key डालें (या .env / Secrets में सेट करें)।",
        "voice_label": "🎙️ आवाज़ में बोलें",
        "voice_send": "वॉइस भेजें",
        "chat_placeholder": "लिखें या फ़ोटो/फ़ाइल अपलोड करें...",
        "file_fallback_prompt": "कृपया इस फ़ाइल को देखकर संक्षेप में बताएं।",
        "voice_fallback_prompt": "मेरा वॉइस मैसेज सुनकर जवाब दें या काम पूरा करें।",
        "mode_label": "मोड",
        "modes": {
            "chat": "💬 चैट",
            "summarize": "📝 सारांश",
            "rewrite": "✍️ फिर से लिखें",
            "brainstorm": "💡 आइडियाज़",
        },
        "tone_label": "लहजा (Tone)",
        "web_label": "🌐 वेब खोज",
        "web_help": "चालू रहने पर नोट्स, टास्क और मेमोरी सेव नहीं होंगे।",
        "model_label": "Model",
        "thinking_label": "Thinking level",
        "persona_label": "Persona",
        "system_prompt_label": "System instructions",
        "clear_chat": "🗑️ चैट साफ़ करें",
        "download_chat": "⬇️ चैट डाउनलोड",
        "tasks_label": "✅ टास्क और रिमाइंडर",
        "calendar_btn": "📅 कैलेंडर में जोड़ें",
        "notes_label": "🗒️ नोट्स",
        "memory_label": "🧠 मेमोरी",
        "delete_all": "सब हटाएँ",
        "thinking_spinner": "सोच रहा हूँ...",
        "error_prefix": "जवाब नहीं मिल सका। कृपया फिर से कोशिश करें।",
        "empty_reply": "कोई जवाब नहीं आया। अपना सवाल थोड़ा बदलकर भेजें।",
        "starters": [
            ("💡 प्रोजेक्ट आइडिया", "मुझे Python और Gemini API से 3 अनोखे प्रोजेक्ट आइडिया बताओ।"),
            ("🎤 IELTS टिप्स", "IELTS Speaking सुधारने के 3 आसान टिप्स हिंदी और English में दो।"),
            ("🧠 कॉन्सेप्ट समझें", "API rate limit क्या होता है, आसान Hinglish में समझाओ।"),
        ],
        "default_system_prompt": (
            "You are Nexus Infinity AI, a helpful Hindi-English assistant. "
            "Match the user's language naturally (Hindi, Hinglish, or English). "
            "Keep explanations clear, structured, and concise."
        ),
    },
    "ta": {
        "name": "தமிழ்",
        "rtl": False,
        "subtitle": "தமிழ் அல்லது English — உங்களுக்குப் பிடித்த மொழியில் கேளுங்கள்",
        "language_label": "🌐 மொழி",
        "auto_label": "Auto",
        "settings_header": "⚡ அமைப்புகள்",
        "api_key_label": "Gemini API Key",
        "api_key_help": ".env அல்லது Secrets-ல் GEMINI_API_KEY இருந்தால் இதை காலியாக விடவும்.",
        "api_key_missing": "தொடங்க sidebar-ல் Gemini API key உள்ளிடவும் (அல்லது .env / Secrets-ல் அமைக்கவும்).",
        "voice_label": "🎙️ குரலில் பேசுங்கள்",
        "voice_send": "குரல் அனுப்பு",
        "chat_placeholder": "எழுதுங்கள் அல்லது படம்/கோப்பு இணைக்கவும்...",
        "file_fallback_prompt": "இந்தக் கோப்பைப் பார்த்து சுருக்கமாகச் சொல்லுங்கள்.",
        "voice_fallback_prompt": "என் குரல் செய்தியைக் கேட்டுப் பதிலளிக்கவும்.",
        "mode_label": "முறை",
        "modes": {
            "chat": "💬 அரட்டை",
            "summarize": "📝 சுருக்கம்",
            "rewrite": "✍️ மறுஎழுத்து",
            "brainstorm": "💡 யோசனைகள்",
        },
        "tone_label": "நடை (Tone)",
        "web_label": "🌐 இணையத் தேடல்",
        "web_help": "ஆனில் இருந்தால் குறிப்புகள், பணிகள் மற்றும் நினைவகம் சேமிக்கப்படாது.",
        "model_label": "Model",
        "thinking_label": "Thinking level",
        "persona_label": "Persona",
        "system_prompt_label": "System instructions",
        "clear_chat": "🗑️ அரட்டையை அழி",
        "download_chat": "⬇️ பதிவிறக்கு",
        "tasks_label": "✅ பணிகள் & நினைவூட்டல்கள்",
        "calendar_btn": "📅 நாள்காட்டியில் சேர்",
        "notes_label": "🗒️ குறிப்புகள்",
        "memory_label": "🧠 நினைவகம்",
        "delete_all": "அனைத்தையும் அழி",
        "thinking_spinner": "சிந்திக்கிறது...",
        "error_prefix": "பதில் பெற முடியவில்லை. மீண்டும் முயற்சிக்கவும்.",
        "empty_reply": "பதில் எதுவும் வரவில்லை. கேள்வியை மாற்றி அனுப்பவும்.",
        "starters": [
            ("💡 ப்ராஜெக்ட் யோசனை", "Python மற்றும் Gemini API கொண்டு 3 தனித்துவமான ப்ராஜெக்ட் யோசனைகளைக் கூறு."),
            ("🎤 IELTS குறிப்புகள்", "IELTS Speaking திறனை மேம்படுத்த 3 எளிய குறிப்புகளைத் தருக."),
            ("🧠 கருத்து விளக்கம்", "API rate limit எப்படி செயல்படுகிறது என்பதை எளிய தமிழில் விளக்கு."),
        ],
        "default_system_prompt": (
            "You are Nexus Infinity AI, a helpful Tamil-English assistant. "
            "Match the user's language naturally (Tamil, Tanglish, or English). "
            "Keep explanations clear, structured, and concise."
        ),
    },
    "ur": {
        "name": "اردو",
        "rtl": True,
        "subtitle": "اردو، Roman Urdu یا English — جیسے چاہیں پوچھیں",
        "language_label": "🌐 زبان",
        "auto_label": "Auto",
        "settings_header": "⚡ سیٹنگز",
        "api_key_label": "Gemini API Key",
        "api_key_help": "اگر .env یا Secrets میں GEMINI_API_KEY موجود ہے تو اسے خالی چھوڑ دیں۔",
        "api_key_missing": "شروع کرنے کے لیے sidebar میں Gemini API key درج کریں۔",
        "voice_label": "🎙️ آواز میں بولیں",
        "voice_send": "وائس بھیجیں",
        "chat_placeholder": "لکھیں یا تصویر/فائل منسلک کریں...",
        "file_fallback_prompt": "اس فائل کا خلاصہ بیان کریں۔",
        "voice_fallback_prompt": "میرا وائس پیغام سن کر جواب دیں۔",
        "mode_label": "موڈ",
        "modes": {
            "chat": "💬 چیٹ",
            "summarize": "📝 خلاصہ",
            "rewrite": "✍️ دوبارہ لکھیں",
            "brainstorm": "💡 آئیڈیاز",
        },
        "tone_label": "لہجہ",
        "web_label": "🌐 ویب سرچ",
        "web_help": "آن ہونے پر نوٹس، ٹاسک اور میموری محفوظ نہیں ہوں گے۔",
        "model_label": "Model",
        "thinking_label": "Thinking level",
        "persona_label": "Persona",
        "system_prompt_label": "System instructions",
        "clear_chat": "🗑️ چیٹ صاف کریں",
        "download_chat": "⬇️ چیٹ ڈاؤنلوڈ",
        "tasks_label": "✅ ٹاسک اور یاد دہانیاں",
        "calendar_btn": "📅 کیلنڈر میں شامل کریں",
        "notes_label": "🗒️ نوٹس",
        "memory_label": "🧠 میموری",
        "delete_all": "سب مٹا دیں",
        "thinking_spinner": "سوچ رہا ہوں...",
        "error_prefix": "جواب حاصل نہیں ہو سکا۔ دوبارہ کوشش کریں۔",
        "empty_reply": "کوئی جواب نہیں آیا۔ سوال بدل کر دوبارہ بھیجیں۔",
        "starters": [
            ("💡 پروجیکٹ آئیڈیاز", "Python اور Gemini API کے ساتھ 3 بہترین پروجیکٹ آئیڈیاز دیں۔"),
            ("🎤 IELTS ٹپس", "IELTS Speaking بہتر بنانے کی 3 آسان ٹپس بتائیں۔"),
            ("🧠 وضاحت کریں", "API rate limits کیسے کام کرتی ہیں، آسان الفاظ میں سمجھائیں۔"),
        ],
        "default_system_prompt": (
            "You are Nexus Infinity AI, a helpful Urdu-English assistant. "
            "Match the user's language naturally (Urdu, Roman Urdu, or English). "
            "Keep explanations clear, structured, and concise."
        ),
    },
    "ar": {
        "name": "العربية",
        "rtl": True,
        "subtitle": "اسأل بأي لغة — نص، صوت، صورة أو ملف",
        "language_label": "🌐 اللغة",
        "auto_label": "Auto",
        "settings_header": "⚡ الإعدادات",
        "api_key_label": "Gemini API Key",
        "api_key_help": "اتركه فارغاً إذا كان GEMINI_API_KEY مضبوطاً في .env أو Secrets.",
        "api_key_missing": "أضف مفتاح Gemini API في الشريط الجانبي للبدء.",
        "voice_label": "🎙️ تحدث بالصوت",
        "voice_send": "إرسال الصوت",
        "chat_placeholder": "اكتب رسالة أو أرفق صورة/ملف...",
        "file_fallback_prompt": "يرجى مراجعة هذا الملف وتقديم ملخص موجز.",
        "voice_fallback_prompt": "استمع إلى رسالتي الصوتية وأجب أو نفّذ المطلوب.",
        "mode_label": "الوضع",
        "modes": {
            "chat": "💬 محادثة",
            "summarize": "📝 تلخيص",
            "rewrite": "✍️ إعادة صياغة",
            "brainstorm": "💡 عصف ذهني",
        },
        "tone_label": "الأسلوب",
        "web_label": "🌐 بحث الويب",
        "web_help": "عند التفعيل، لن يتم حفظ الملاحظات والمهام والذاكرة.",
        "model_label": "Model",
        "thinking_label": "Thinking level",
        "persona_label": "Persona",
        "system_prompt_label": "System instructions",
        "clear_chat": "🗑️ مسح المحادثة",
        "download_chat": "⬇️ تنزيل المحادثة",
        "tasks_label": "✅ المهام والتذكيرات",
        "calendar_btn": "📅 إضافة للتقويم",
        "notes_label": "🗒️ الملاحظات",
        "memory_label": "🧠 الذاكرة",
        "delete_all": "حذف الكل",
        "thinking_spinner": "جارٍ التفكير...",
        "error_prefix": "تعذّر جلب الرد. حاول مرة أخرى.",
        "empty_reply": "لم يصل أي رد. جرّب إعادة صياغة سؤالك.",
        "starters": [
            ("💡 أفكار مشاريع", "أعطني 3 أفكار مشاريع مميزة باستخدام Python وGemini API."),
            ("🎤 نصائح IELTS", "أعطني 3 نصائح سريعة لتحسين الطلاقة في IELTS Speaking."),
            ("🧠 شرح مفهوم", "اشرح كيف تعمل API rate limits بطريقة بسيطة."),
        ],
        "default_system_prompt": (
            "You are Nexus Infinity AI, a helpful Arabic-English assistant. "
            "Match the user's language naturally (Arabic or English). "
            "Keep explanations clear, structured, and concise."
        ),
    },
    "es": {
        "name": "Español",
        "rtl": False,
        "subtitle": "Pregunta lo que quieras en tu idioma — texto, voz, imagen o archivo",
        "language_label": "🌐 Idioma",
        "auto_label": "Auto",
        "settings_header": "⚡ Configuración",
        "api_key_label": "Gemini API Key",
        "api_key_help": "Déjalo vacío si GEMINI_API_KEY ya está en .env o Secrets.",
        "api_key_missing": "Agrega tu Gemini API key en la barra lateral para comenzar.",
        "voice_label": "🎙️ Habla por voz",
        "voice_send": "Enviar voz",
        "chat_placeholder": "Escribe un mensaje o adjunta una imagen/archivo...",
        "file_fallback_prompt": "Revisa este archivo y dame un resumen breve.",
        "voice_fallback_prompt": "Escucha mi mensaje de voz y responde o realiza la tarea.",
        "mode_label": "Modo",
        "modes": {
            "chat": "💬 Chat",
            "summarize": "📝 Resumir",
            "rewrite": "✍️ Reescribir",
            "brainstorm": "💡 Lluvia de ideas",
        },
        "tone_label": "Tono",
        "web_label": "🌐 Búsqueda web",
        "web_help": "Si está activo, no se guardarán notas, tareas ni memoria.",
        "model_label": "Model",
        "thinking_label": "Thinking level",
        "persona_label": "Persona",
        "system_prompt_label": "System instructions",
        "clear_chat": "🗑️ Limpiar chat",
        "download_chat": "⬇️ Descargar chat",
        "tasks_label": "✅ Tareas y recordatorios",
        "calendar_btn": "📅 Añadir al calendario",
        "notes_label": "🗒️ Notas",
        "memory_label": "🧠 Memoria",
        "delete_all": "Borrar todo",
        "thinking_spinner": "Pensando...",
        "error_prefix": "No se pudo obtener respuesta. Inténtalo de nuevo.",
        "empty_reply": "No hubo respuesta. Intenta reformular tu pregunta.",
        "starters": [
            ("💡 Ideas de proyectos", "Dame 3 ideas únicas de proyectos con Python y Gemini API."),
            ("🎤 Tips IELTS", "Dame 3 consejos rápidos para mejorar mi fluidez en IELTS Speaking."),
            ("🧠 Explica un tema", "Explícame cómo funcionan los límites de tasa de una API de forma simple."),
        ],
        "default_system_prompt": (
            "You are Nexus Infinity AI, a helpful Spanish-English assistant. "
            "Match the user's language naturally (Spanish or English). "
            "Keep explanations clear, structured, and concise."
        ),
    },
    "fr": {
        "name": "Français",
        "rtl": False,
        "subtitle": "Posez vos questions dans votre langue — texte, voix, image ou fichier",
        "language_label": "🌐 Langue",
        "auto_label": "Auto",
        "settings_header": "⚡ Paramètres",
        "api_key_label": "Gemini API Key",
        "api_key_help": "Laissez vide si GEMINI_API_KEY est déjà défini dans .env ou Secrets.",
        "api_key_missing": "Ajoutez votre clé API Gemini dans la barre latérale pour commencer.",
        "voice_label": "🎙️ Parler",
        "voice_send": "Envoyer l'audio",
        "chat_placeholder": "Écrivez un message ou joignez une image/un fichier...",
        "file_fallback_prompt": "Veuillez examiner ce fichier et faire un bref résumé.",
        "voice_fallback_prompt": "Écoutez mon message vocal et répondez-y.",
        "mode_label": "Mode",
        "modes": {
            "chat": "💬 Discussion",
            "summarize": "📝 Résumer",
            "rewrite": "✍️ Réécrire",
            "brainstorm": "💡 Idées",
        },
        "tone_label": "Ton",
        "web_label": "🌐 Recherche web",
        "web_help": "Lorsqu'elle est activée, les notes, tâches et mémoire ne sont pas enregistrées.",
        "model_label": "Model",
        "thinking_label": "Thinking level",
        "persona_label": "Persona",
        "system_prompt_label": "System instructions",
        "clear_chat": "🗑️ Effacer",
        "download_chat": "⬇️ Télécharger",
        "tasks_label": "✅ Tâches & rappels",
        "calendar_btn": "📅 Ajouter au calendrier",
        "notes_label": "🗒️ Notes",
        "memory_label": "🧠 Mémoire",
        "delete_all": "Tout effacer",
        "thinking_spinner": "Réflexion...",
        "error_prefix": "Impossible d'obtenir une réponse. Réessayez.",
        "empty_reply": "Aucune réponse reçue. Essayez de reformuler.",
        "starters": [
            ("💡 Idées de projets", "Donne-moi 3 idées originales de projets avec Python et l'API Gemini."),
            ("🎤 Conseils IELTS", "Donne-moi 3 conseils rapides pour améliorer mon aisance à l'oral IELTS."),
            ("🧠 Expliquer un concept", "Explique simplement comment fonctionnent les limites de requêtes API."),
        ],
        "default_system_prompt": (
            "You are Nexus Infinity AI, a helpful French-English assistant. "
            "Match the user's language naturally (French or English). "
            "Keep explanations clear, structured, and concise."
        ),
    },
}


def _parse_tag(tag: str | None) -> tuple[str, str]:
    if not tag:
        return "", ""
    cleaned = tag.strip().lower().replace("_", "-")
    parts = cleaned.split("-")
    lang = parts[0] if parts else ""
    region = parts[1] if len(parts) > 1 else ""
    return lang, region


def _parse_accept_language(header: str | None) -> list[tuple[str, str]]:
    if not header:
        return []
    items: list[tuple[float, int, str, str]] = []
    for idx, chunk in enumerate(header.split(",")):
        piece = chunk.strip()
        if not piece:
            continue
        sections = [s.strip() for s in piece.split(";")]
        lang, region = _parse_tag(sections[0])
        q = 1.0
        for param in sections[1:]:
            if param.lower().startswith("q="):
                try:
                    q = float(param[2:])
                except ValueError:
                    q = 0.0
        if lang and q > 0:
            items.append((q, -idx, lang, region))
    items.sort(reverse=True)
    return [(lang, region) for _, _, lang, region in items]


def detect_language(
    locale: str | None = None,
    accept_language: str | None = None,
    timezone: str | None = None,
) -> str:
    """Detect the best UI language from browser locale, Accept-Language header, and timezone."""
    loc_lang, loc_region = _parse_tag(locale)
    if loc_lang in TRANSLATIONS and loc_lang != "en":
        return loc_lang

    header_langs = _parse_accept_language(accept_language)
    for lang, _region in header_langs:
        if lang in TRANSLATIONS and lang != "en":
            return lang

    if loc_region in REGION_TAG_TO_LANG:
        return REGION_TAG_TO_LANG[loc_region]

    for _lang, region in header_langs:
        if region in REGION_TAG_TO_LANG:
            return REGION_TAG_TO_LANG[region]

    if timezone and timezone in REGION_TZ_TO_LANG:
        return REGION_TZ_TO_LANG[timezone]

    return "en"

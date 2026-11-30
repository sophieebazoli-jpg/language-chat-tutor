import streamlit as st
import streamlit.components.v1 as components
import json
from deep_translator import GoogleTranslator

# 1. Memória do aplicativo
if "started" not in st.session_state:
    st.session_state.started = False
if "messages" not in st.session_state:
    st.session_state.messages = []
if "show_topics" not in st.session_state:
    st.session_state.show_topics = False

LANG_CODES = {
    "English": "en",
    "Portuguese": "pt",
    "German": "de",
    "Spanish": "es",
    "French": "fr"
}

BACKUP_DICT = {
    "hello": "olá", "how": "como", "is": "está / é", "your": "seu / sua",
    "day": "dia", "going": "indo", "today": "hoje", "let's": "vamos",
    "talk": "falar / conversar", "about": "sobre", "what": "o que / qual",
    "do": "(verbo auxiliar)", "you": "você", "like": "gosta", "most": "mais",
    "it": "isso", "that": "isso", "really": "realmente", "interesting": "interessante",
    "why": "por que", "feel": "sente", "way": "jeito / maneira",
    "hallo": "olá", "wie": "como", "läuft": "vai / corre", "dein": "seu",
    "tag": "dia", "heute": "hoje", "hola": "olá", "bonjour": "olá"
}

def translate_text(text, source_lang, target_lang):
    if source_lang == target_lang:
        return text
    src_code = LANG_CODES.get(source_lang, "en")
    tgt_code = LANG_CODES.get(target_lang, "pt")
    try:
        return GoogleTranslator(source=src_code, target=tgt_code).translate(text)
    except Exception:
        clean = text.lower().strip(".,!?¡¿")
        return BACKUP_DICT.get(clean, "Traduzindo...")

# Função que cria um balão onde cada palavra da frase é clicável!
def render_interactive_bot_bubble(text, translation, target_lang, native_lang, msg_index):
    words = text.split()
    word_map = {}
    spans_html = []

    # Traduz cada palavra em segundo plano e cria o pedaço clicável
    for w in words:
        clean = w.strip(".,!?¡¿")
        if clean and clean not in word_map:
            word_map[clean] = translate_text(clean, target_lang, native_lang)
        spans_html.append(
            f'<span class="clickable-word" onclick="showWord(\'{clean}\')">{w}</span>'
        )

    sentence_html = " ".join(spans_html)
    word_map_json = json.dumps(word_map)

    html_code = f"""
    <div style="font-family: sans-serif; margin-bottom: 4px;">
        <div style="background-color: #f0f2f6; color: #111; padding: 12px 16px; border-radius: 16px 16px 16px 4px; max-width: 82%; display: inline-block; box-shadow: 0 1px 2px rgba(0,0,0,0.05);">
            <div style="font-size: 15px; line-height: 1.5;">{sentence_html}</div>
            <div style="font-size: 12px; color: #666; margin-top: 5px;">{translation}</div>
            <div id="popup_{msg_index}" style="display: none; margin-top: 8px; padding: 6px 10px; background-color: #1e3c72; color: white; border-radius: 8px; font-size: 13px;"></div>
        </div>
    </div>
    <style>
        .clickable-word {{
            cursor: pointer;
            border-radius: 4px;
            padding: 1px 2px;
            transition: background-color 0.15s;
        }}
        .clickable-word:hover {{
            background-color: #d0e2ff;
            text-decoration: underline dotted #1e3c72;
        }}
    </style>
    <script>
        const translations_{msg_index} = {word_map_json};
        function showWord(word) {{
            const box = document.getElementById("popup_{msg_index}");
            if (!word) return;
            const meaning = translations_{msg_index}[word] || "Sem tradução";
            box.style.display = "block";
            box.innerHTML = "📖 <b>" + word + "</b>: " + meaning + " <span style='float:right; cursor:pointer; opacity:0.8;' onclick='this.parentElement.style.display=\\"none\\"'>✖</span>";
        }}
    </script>
    """
    components.html(html_code, height=115)

# ==========================================
# TELA 1: ESCOLHA DE IDIOMAS
# ==========================================
if not st.session_state.started:
    st.title("🤖 Language Chat Tutor")
    st.caption("Choose your languages to start practicing!")

    col1, col2 = st.columns(2)
    with col1:
        native = st.selectbox("What is your native language?", ["Portuguese", "English", "Spanish", "German", "French"])
    with col2:
        target = st.selectbox("Which language do you want to practice?", ["English", "German", "Spanish", "French", "Portuguese"])

    if st.button("Start Chat 🚀", use_container_width=True):
        st.session_state.native_lang = native
        st.session_state.target_lang = target
        st.session_state.started = True
        
        greetings = {
            "English": ("Hello! How is your day going today?", "Olá! Como está indo o seu dia hoje?"),
            "German": ("Hallo! Wie läuft dein Tag heute?", "Olá! Como está indo o seu dia hoje?"),
            "Spanish": ("¡Hola! ¿Cómo va tu día hoy?", "Olá! Como está indo o seu dia hoje?"),
            "French": ("Bonjour ! Comment se passe ta journée aujourd'hui ?", "Olá! Como está indo o seu dia hoje?"),
            "Portuguese": ("Olá! Como está indo o seu dia hoje?", "Hello! How is your day going today?")
        }
        msg, trans = greetings.get(target, greetings["English"])
        st.session_state.messages.append({"role": "bot", "text": msg, "translation": trans})
        st.rerun()

# ==========================================
# TELA 2: O CHAT COM PALAVRAS CLICÁVEIS NA FRASE
# ==========================================
else:
    if st.button("← Change Language"):
        st.session_state.started = False
        st.session_state.messages = []
        st.rerun()

    st.markdown(
        f"""
        <div style="background: linear-gradient(135deg, #1e3c72, #2a5298); border-radius: 16px; padding: 20px; text-align: center; color: white; margin-bottom: 15px;">
            <div style="font-size: 64px;">🤖</div>
            <div style="font-weight: bold; font-size: 16px;">RoboTutor • Online</div>
            <div style="font-size: 12px; opacity: 0.8;">Practicing: {st.session_state.target_lang} • Tap any word in the chat!</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("💡 Topic Introduction", use_container_width=True):
        st.session_state.show_topics = not st.session_state.show_topics

    if st.session_state.show_topics:
        topic = st.text_input("Search any book, movie, or theme:", placeholder="Ex: Harry Potter, Interstellar, Travel...")
        if st.button("Start Topic ✨") and topic:
            templates = {
                "English": f"Let's talk about {topic}! What do you like most about it?",
                "German": f"Lass uns über {topic} sprechen! Was gefällt dir daran am besten?",
                "Spanish": f"¡Hablemos sobre {topic}! ¿Qué es lo que más te gusta de esto?",
                "French": f"Parlons de {topic} ! Qu'est-ce que tu aimes le plus à ce sujet ?",
                "Portuguese": f"Vamos falar sobre {topic}! O que você mais gosta nisso?"
            }
            q = templates.get(st.session_state.target_lang, templates["English"])
            t = templates.get(st.session_state.native_lang, templates["Portuguese"])
            st.session_state.messages.append({"role": "bot", "text": q, "translation": t})
            st.session_state.show_topics = False
            st.rerun()

    # Desenhando os balões de conversa
    for idx, m in enumerate(st.session_state.messages):
        if m["role"] == "bot":
            render_interactive_bot_bubble(
                m["text"], m["translation"],
                st.session_state.target_lang, st.session_state.native_lang, idx
            )
        else:
            st.markdown(
                f"""
                <div style="background-color: #dcf0ff; color: #111; padding: 12px 16px; border-radius: 16px 4px 16px 16px; max-width: 80%; margin-left: auto; margin-bottom: 10px; text-align: right;">
                    <div style="font-size: 15px;">{m['text']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    user_reply = st.chat_input("Type your reply here...")
    if user_reply:
        st.session_state.messages.append({"role": "user", "text": user_reply})
        replies = {
            "English": "That is really interesting! Why do you feel that way?",
            "German": "Das ist wirklich interessant! Warum denkst du so darüber?",
            "Spanish": "¡Eso es muy interesante! ¿Por qué te sientes así?",
            "French": "C'est vraiment intéressant ! Pourquoi penses-tu cela ?",
            "Portuguese": "Isso é muito interessante! Por que você pensa assim?"
        }
        bot_reply = replies.get(st.session_state.target_lang, replies["English"])
        bot_trans = replies.get(st.session_state.native_lang, replies["Portuguese"])
        st.session_state.messages.append({"role": "bot", "text": bot_reply, "translation": bot_trans})
        st.rerun()
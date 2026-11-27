import streamlit as st

# 1. Memória do aplicativo (para saber se o chat já começou e guardar as mensagens)
if "started" not in st.session_state:
    st.session_state.started = False
if "messages" not in st.session_state:
    st.session_state.messages = []
if "show_topics" not in st.session_state:
    st.session_state.show_topics = False

# ==========================================
# TELA 1: ESCOLHA DE IDIOMAS (Some depois!)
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
        
        # Primeira saudação automática igual à Learna!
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
# TELA 2: O CHAT COM ROBOZINHO E BALÕES
# ==========================================
else:
    # Botão discreto no topo caso queira trocar o idioma depois
    if st.button("← Change Language"):
        st.session_state.started = False
        st.session_state.messages = []
        st.rerun()

    # Palco do Robozinho fofo no topo (igual ao topo da Learna!)
    st.markdown(
        """
        <div style="background: linear-gradient(135deg, #1e3c72, #2a5298); border-radius: 16px; padding: 20px; text-align: center; color: white; margin-bottom: 15px;">
            <div style="font-size: 64px;">🤖</div>
            <div style="font-weight: bold; font-size: 16px;">RoboTutor • Online</div>
            <div style="font-size: 12px; opacity: 0.8;">Practicing: """ + st.session_state.target_lang + """</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Botão "Topic Introduction" (estilo o botão Inspirar!)
    if st.button("💡 Topic Introduction", use_container_width=True):
        st.session_state.show_topics = not st.session_state.show_topics

    if st.session_state.show_topics:
        topic = st.text_input("Search any book, movie, or theme:", placeholder="Ex: Harry Potter, Interstellar, Travel...")
        if st.button("Start Topic ✨") and topic:
            if st.session_state.target_lang == "English":
                q = f"Let's talk about {topic}! What do you like most about it?"
            elif st.session_state.target_lang == "German":
                q = f"Lass uns über {topic} sprechen! Was gefällt dir daran am besten?"
            elif st.session_state.target_lang == "Spanish":
                q = f"¡Hablemos sobre {topic}! ¿Qué es lo que más te gusta de esto?"
            elif st.session_state.target_lang == "French":
                q = f"Parlons de {topic} ! Qu'est-ce que tu aimes le plus à ce sujet ?"
            else:
                q = f"Vamos falar sobre {topic}! O que você mais gosta nisso?"
            
            t = f"Vamos falar sobre {topic}! O que você mais gosta nisso?"
            st.session_state.messages.append({"role": "bot", "text": q, "translation": t})
            st.session_state.show_topics = False
            st.rerun()

    # Desenhando os balões de conversa (cinza à esquerda para o robô, azul à direita para você!)
    for m in st.session_state.messages:
        if m["role"] == "bot":
            st.markdown(
                f"""
                <div style="background-color: #f0f2f6; color: #111; padding: 12px 16px; border-radius: 16px 16px 16px 4px; max-width: 80%; margin-bottom: 10px;">
                    <div style="font-size: 15px;">{m['text']}</div>
                    <div style="font-size: 12px; color: #666; margin-top: 4px;">{m['translation']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"""
                <div style="background-color: #dcf0ff; color: #111; padding: 12px 16px; border-radius: 16px 16px 4px 16px; max-width: 80%; margin-left: auto; margin-bottom: 10px; text-align: right;">
                    <div style="font-size: 15px;">{m['text']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    # Caixa de texto embaixo para você responder no chat
    user_reply = st.chat_input("Type your reply here...")
    if user_reply:
        st.session_state.messages.append({"role": "user", "text": user_reply})
        st.session_state.messages.append({
            "role": "bot",
            "text": "That's really interesting! Can you tell me more about why you think that?",
            "translation": "Isso é muito interessante! Você pode me contar mais sobre o porquê de você achar isso?"
        })
        st.rerun()
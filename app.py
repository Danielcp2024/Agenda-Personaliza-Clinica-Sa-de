import streamlit as st

# Configuração da página
st.set_page_config(page_title="Clínica Saúde", layout="centered")

# CSS para as cores (Branco, Azul Claro, Azul Escuro)
# Corrigido: unsafe_allow_html
st.markdown("""
    <style>
    .stApp { background-color: white; }
    .header-clinica { 
        color: #003366; 
        text-align: center; 
        background-color: #87CEEB; 
        padding: 20px; 
        border-radius: 10px; 
        font-size: 32px;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .stButton>button { 
        background-color: #E0F2F7; 
        color: #003366; 
        border: 1px solid #87CEEB; 
        width: 100%; 
    }
    .stButton>button:hover { 
        background-color: #003366; 
        color: white; 
    }
    p, label, h3 { color: #003366 !important; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<div class="header-clinica">Clínica Saúde</div>', unsafe_allow_html=True)

# Dados simulados (Session State mantém os dados enquanto o navegador está aberto)
if 'vagas' not in st.session_state:
    st.session_state.vagas = {
        "Dr. Arnaldo (Cardiologia)": ["09:00", "10:00", "11:00"],
        "Dra. Beatriz (Pediatria)": ["14:00", "15:00", "16:00"],
        "Dr. Carlos (Ortopedia)": ["08:00", "13:00", "17:00"]
    }

# Chatbot simulado
st.write("🤖 **Olá! Bem-vindo à Clínica Saúde.**")
nome = st.text_input("Qual seu nome completo?")
cpf = st.text_input("Digite seu CPF:")
info = st.text_input("Sua cidade e idade:")

if nome and cpf and info:
    st.write("---")
    st.write("👉 **Escolha um especialista e horário abaixo:**")

    # Criar colunas para os médicos
    cols = st.columns(len(st.session_state.vagas))

    for i, (medico, horarios) in enumerate(st.session_state.vagas.items()):
        with cols[i]:
            st.subheader(medico)
            for h in horarios:
                if st.button(f"Reservar {h}", key=f"{medico}-{h}"):
                    # Formatação da mensagem para o Link do WhatsApp
                    mensagem = (f"🏥 *NOVO AGENDAMENTO*%0A%0A"
                                f"👤 *Paciente:* {nome}%0A"
                                f"🆔 *CPF:* {cpf}%0A"
                                f"📍 *Cidade/Idade:* {info}%0A"
                                f"🩺 *Médico:* {medico}%0A"
                                f"⏰ *Horário:* {h}%0A%0A"
                                f"⚠️ _Desistência com no mínimo 1h de antecedência._")

                    link_whatsapp = f"https://wa.me/5517996630289?text={mensagem}"

                    st.success(f"✅ Quase lá, {nome}! Clique no botão abaixo para finalizar pelo WhatsApp.")

                    # Botão verde estilo WhatsApp
                    st.markdown(f'''
                        <a href="{link_whatsapp}" target="_blank" style="text-decoration:none;">
                            <div style="background-color: #25D366; color: white; text-align: center; padding: 15px; border-radius: 10px; font-weight: bold; font-size: 18px;">
                                FINALIZAR NO WHATSAPP 📱
                            </div>
                        </a>
                    ''', unsafe_allow_html=True)
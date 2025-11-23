# app.py
import streamlit as st
import pandas as pd

# ---------------------------------------------------
# CONFIGURAÇÕES INICIAIS
# ---------------------------------------------------
st.set_page_config(
    page_title="Carnaval de Olinda 2026 🎭",
    page_icon="🎉",
    layout="wide",
)

st.title("🎭 Dashboard Carnaval de Olinda 2026")

# ---------------------------------------------------
# FUNÇÕES DE CARREGAMENTO DE DADOS
# ---------------------------------------------------
@st.cache_data
def carregar_dados():
    try:
        blocos = pd.read_csv("data/blocos.csv")
        banheiros = pd.read_csv("data/Banheiros.csv")
        pontos_venda = pd.read_csv("data/Bebidas.csv")
        st.markdown("✅ Dados carregados com sucesso!")
    except FileNotFoundError:
        st.markdown("Dados não encontrados!")
        # Dados simulados se os CSVs ainda não existirem
        blocos = pd.DataFrame({
            "DIA": ["SEXTA", "SÁBADO"],
            "DATA": ["2026-02-13", "2026-02-14"],
            "HORARIO": ["16:00", "09:00"],
            "BLOCO / TROÇA": ["Arrastão do Maestro Óseas", "Sibito Baleado"],
            "LOCAL": ["Bar do Ró", "Rua Coronel Joaquim Cavalcanti, 201"]
        })

        banheiros = pd.DataFrame({
            "DIA": ["SEXTA", "SÁBADO"],
            "LOCAL": ["Praça do Carmo", "Largo do Amparo"],
            "TIPO": ["Público", "Privado"],
            "OBSERVAÇÃO": ["Banheiro químico", "Banheiro pago R$2"]
        })

        pontos_venda = pd.DataFrame({
            "DIA": ["SEXTA", "SÁBADO"],
            "LOCAL": ["Bar do Ró", "Alto da Sé"],
            "TIPO": ["Bar", "Ambulante"],
            "OBSERVAÇÃO": ["Vende cerveja e água", "Aceita Pix"]
        })

    return blocos, banheiros, pontos_venda


blocos, banheiros, pontos_venda = carregar_dados()

# ---------------------------------------------------
# NAVEGAÇÃO (SIDEBAR)
# ---------------------------------------------------
menu = st.sidebar.radio(
    "📍 Navegação",
    ["Programação dos Blocos", "Mapa Interativo", "Monte seu Roteiro", "Informações Úteis"]
)

st.sidebar.markdown("---")
st.sidebar.info("Projeto pessoal • Carnaval de Olinda 2026 🎭")

# ---------------------------------------------------
# PÁGINA: PROGRAMAÇÃO DOS BLOCOS
# ---------------------------------------------------
if menu == "Programação dos Blocos":
    st.subheader("📅 Programação dos Blocos")
    st.write("Filtre e explore os blocos do Carnaval de Olinda 2026.")

    # Filtros
    dias = blocos["DIA"].unique()
    dia_selecionado = st.multiselect("Selecione o(s) dia(s):", dias, default=dias)

    blocos_filtrados = blocos[blocos["DIA"].isin(dia_selecionado)]
    st.dataframe(blocos_filtrados, use_container_width=True)

# ---------------------------------------------------
# PÁGINA: MAPA INTERATIVO
# ---------------------------------------------------
elif menu == "Mapa Interativo":
    st.subheader("🗺️ Mapa Interativo")
    st.write("Visualize blocos, banheiros e pontos de venda no mapa.")

    st.info("⚙️ Em breve: integração com coordenadas geográficas para exibir mapa real.")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Blocos", len(blocos))
    with col2:
        st.metric("Banheiros", len(banheiros))
    with col3:
        st.metric("Pontos de venda", len(pontos_venda))

    st.dataframe(banheiros, use_container_width=True)

# ---------------------------------------------------
# PÁGINA: MONTE SEU ROTEIRO
# ---------------------------------------------------
elif menu == "Monte seu Roteiro":
    st.subheader("🗓️ Monte seu Roteiro de Blocos")
    st.write("Selecione os blocos que deseja visitar e crie seu itinerário.")

    blocos_opcoes = blocos["BLOCO / TROÇA"].unique()
    blocos_escolhidos = st.multiselect("Escolha seus blocos favoritos:", blocos_opcoes)

    roteiro = blocos[blocos["BLOCO / TROÇA"].isin(blocos_escolhidos)]

    if not roteiro.empty:
        st.success(f"Você selecionou {len(roteiro)} bloco(s)!")
        st.dataframe(roteiro, use_container_width=True)
        st.download_button(
            label="⬇️ Baixar roteiro em CSV",
            data=roteiro.to_csv(index=False).encode("utf-8"),
            file_name="roteiro_carnaval_olinda.csv",
            mime="text/csv"
        )
    else:
        st.info("Selecione pelo menos um bloco para montar seu roteiro.")

# ---------------------------------------------------
# PÁGINA: INFORMAÇÕES ÚTEIS
# ---------------------------------------------------
elif menu == "Informações Úteis":
    st.subheader("ℹ️ Informações Úteis")
    st.write("Dicas e informações para aproveitar o Carnaval com segurança e alegria.")

    st.markdown("""
    **🚻 Banheiros Públicos e Privados**
    - Banheiros públicos estarão distribuídos em pontos estratégicos.
    - Alguns estabelecimentos privados oferecem acesso pago.

    **🍻 Pontos de Venda**
    - Bares, ambulantes e pontos fixos credenciados.
    - Prefira locais com preços visíveis e higiene adequada.

    **🚫 Segurança**
    - Evite portar objetos de valor.
    - Utilize pochete frontal ou doleira.
    - Beba água e respeite seus limites.

    **📱 Contatos Úteis**
    - Polícia Militar: 190  
    - SAMU: 192  
    - Prefeitura de Olinda: (81) 3429-XXXX
    """)

# ---------------------------------------------------
# RODAPÉ
# ---------------------------------------------------
st.markdown("---")
st.caption("Desenvolvido por [Seu Nome] • Projeto Dashboard Carnaval de Olinda 2026 🎭")

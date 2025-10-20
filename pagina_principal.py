import streamlit as st

def pagina_principal():
    st.header("Bem vindo ao Streamlit",divider=True)

    mensagens= st.session_state.get("mensagens",)

def main():
    pagina_principal()

    # Executa a função ao rodar o arquivo
    if __name__ == "__main__":
        pagina_principal()





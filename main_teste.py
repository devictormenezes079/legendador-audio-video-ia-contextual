import streamlit as st
import os
from legendador_teste import legendar 

# 1. Configurações de Página (Sempre o primeiro comando)
st.set_page_config(
    page_title="Legendador AI | Victor Menezes",
    page_icon="🎙️",
    layout="wide"
)

# 2. Função para carregar o CSS externo
def carregar_css(arquivo_css):
    if os.path.exists(arquivo_css):
        with open(arquivo_css) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

def meu_app():
    # Insira o estilo do arquivo style.css
    carregar_css("style.css")

    # --- SIDEBAR (Barra Lateral) ---
    with st.sidebar:
        st.title("⚙️ Painel de Controle")
        st.info("Este sistema utiliza inteligência artificial para transcrever áudios e vídeos com alta precisão.")
        st.write("---")
        st.markdown("### Como usar:")
        st.write("1. Envie seu arquivo.")
        st.write("2. Dê um contexto (opcional).")
        st.write("3. Clique em Gerar Legenda.")
        st.write("---")
        st.caption("Desenvolvido por Victor Menezes - SI")

    # Corpo Principal
    st.title("🎙️ Legendador Inteligente")
    st.markdown("#### Gere legendas `.srt` em segundos.")
    st.divider()

    # Organização em Colunas (Input)
    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("### 1. Seleção de Mídia")
        arquivo = st.file_uploader("Upload de .mp3 ou .mp4", type=["mp4", "mp3"])

    with col2:
        st.markdown("### 2. Contexto da IA")
        contexto = st.text_area(
            "Sobre o que é este conteúdo?", 
            placeholder="Ex: Descrições técnicas, nomes próprios ou linguagens de programação...",
            height=121
        )

    # Lógica de Processamento
    if arquivo:
        st.divider()
        
        # Botão centralizado
        if st.button("GERAR LEGENDA"):
            # Salva o buffer do Streamlit em um arquivo físico temporário
            caminho_temp = arquivo.name
            try:
                with open(caminho_temp, "wb") as f:
                    f.write(arquivo.getbuffer())

                with st.spinner("✨ A IA está ouvindo e transcrevendo..."):
                    # Chama o motor do legendador_teste.py
                    legenda = legendar(caminho_temp, contexto)
                    
                    if legenda:
                        st.success(f"Sucesso! '{arquivo.name}' foi processado.")
                        
                        # Colunas de Resultado
                        res_col1, res_col2 = st.columns([2, 1])
                        
                        with res_col1:
                            with st.expander("Visualizar Legenda (SRT)", expanded=True):
                                st.text_area("", legenda, height=300)
                        
                        with res_col2:
                            st.markdown("### 📥 Download")
                            nome_baixar = os.path.splitext(arquivo.name)[0] + ".srt"
                            st.download_button(
                                label="Baixar Arquivo .SRT",
                                data=legenda,
                                file_name=nome_baixar,
                                mime="text/plain",
                                use_container_width=True
                            )
            except Exception as e:
                st.error(f"Ocorreu um erro no processamento: {e}")
            finally:
                # Garante que o arquivo temporário seja removido após o uso
                if os.path.exists(caminho_temp):
                    os.remove(caminho_temp)

# --- EXECUÇÃO ---
if __name__ == "__main__":
    meu_app()
# Sistema de Transcrição e Legendagem com Inteligência Artificial

Este projeto consiste em uma ferramenta de processamento de mídia desenvolvida para automatizar a criação de legendas no formato SRT. 
O sistema integra a tecnologia de reconhecimento de voz Whisper, da OpenAI, a uma interface web intuitiva para facilitar o fluxo de 
trabalho de transcrição de áudio e vídeo.

## Visão Geral

A aplicação foi projetada para resolver a necessidade de transcrições rápidas e precisas. Ao contrário de ferramentas de transcrição 
genéricas, este sistema permite que o usuário forneça um contexto específico antes do processamento. Essa funcionalidade é particularmente
útil para profissionais de áreas técnicas, como Geologia ou Engenharia, pois orienta a inteligência artificial na grafia correta de termos
especializados e nomes próprios.

## Principais Características

- Processamento de arquivos de vídeo (MP4) e áudio (MP3).
- Extração automática de áudio de arquivos de vídeo para otimização de upload.
- Suporte a prompts de contexto para aumento da precisão técnica.
- Interface web desenvolvida para proporcionar uma experiência de uso limpa e eficiente.
- Geração de arquivos de saída compatíveis com os principais players e editores do mercado.

## Tecnologias Utilizadas

O projeto foi construído utilizando o ecossistema Python, aproveitando bibliotecas consolidadas para garantir estabilidade e performance:

* **Linguagem:** Python 3.13+
* **Framework Web:** [Streamlit](https://streamlit.io/)
* **IA de Transcrição:** [OpenAI Whisper-1](https://platform.openai.com/docs/guides/speech-to-text)
* **Processamento de Mídia:** MoviePy / PyDub
* **Estilização:** CSS3 personalizado

## Configuração e Instalação

Para executar este projeto localmente, siga os procedimentos abaixo:

1. Realize o clone deste repositório em sua máquina local.
2. Configure um ambiente virtual Python para isolar as dependências do projeto:
   - python -m venv venv
   - Ative o ambiente (.\venv\Scripts\activate no Windows).
3. Instale os pacotes necessários listados no arquivo de requisitos ou via terminal:
   - pip install streamlit openai moviepy python-dotenv
4. Crie um arquivo nomeado `.env` na raiz do diretório e insira sua credencial de API:
   - OPENAI_API_KEY=sua_chave_aqui
5. Inicie a aplicação através do comando:
   - streamlit run main_teste.py

## Estrutura de Arquivos

- main_teste.py: Gerencia a interface do usuário e o fluxo de interação.
- legendador_teste.py: Contém a lógica de integração com a API e tratamento de mídia.
- style.css: Define a identidade visual da aplicação de forma segregada da lógica.
- .env: Contém informações sensíveis de configuração (não incluído no controle de versão).

## Sobre o Autor

Victor Menezes é graduado em Geologia pela Universidade Federal da Bahia (UFBA) e atualmente graduando em Sistemas de Informação. Este projeto une o conhecimento de domínio técnico com o desenvolvimento de software para criar soluções práticas baseadas em Inteligência Artificial.
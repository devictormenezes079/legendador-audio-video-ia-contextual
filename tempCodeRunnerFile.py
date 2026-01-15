# Coloque um nome de arquivo real aqui para testar este script sozinho
arquivo_alvo = "jornada.mp4" 

if arquivo_alvo:
    resultado = legendar(arquivo_alvo, contexto="Geologia e Sistemas")
    
    if resultado:
        nome_srt = os.path.splitext(arquivo_alvo)[0] + ".srt"
        with open(nome_srt, "w", encoding="utf-8") as f:
            f.write(resultado)
        print(f"Sucesso! Salvo em: {nome_srt}")
else:
    print("Aguardando arquivo para processar...")
from flask import Blueprint, request, jsonify
import os

arquivos_bp = Blueprint("arquivos", __name__)

DIRETORIO_ARQUIVOS = "arquivos/arq_gerados"

# Verificação, se existe um arquivo com nome repetido.
def verificar_arquivo(caminho_completo):
    if not os.path.exists(caminho_completo):
        return False
    return True

# Criando os arquivos ==========================================================.
@arquivos_bp.post("/criar-arquivos")
def criar():
    try:
        dados = request.get_json()

        nome_arquivo = os.path.basename(dados.get("nome").strip())
        conteudo = dados.get("conteudo").strip()

        if(nome_arquivo == "" or conteudo == ""):
            return jsonify({"status": "erro", "mensagem": "Informar o NOME e o CONTEÚDO do arquivo!"}), 400

        # Caso a Pasta não exista, ele cria!
        if not os.path.exists(DIRETORIO_ARQUIVOS):
            os.makedirs(DIRETORIO_ARQUIVOS)

        caminho_completo = os.path.join(DIRETORIO_ARQUIVOS, nome_arquivo)

        if verificar_arquivo(caminho_completo):
            return jsonify({"status": "erro", "mensagem": f"O ARQUIVO '{nome_arquivo}', já existe!"}), 400

        with open(caminho_completo, "w", encoding="utf-8") as arquivo:
            arquivo.write(conteudo)

        return jsonify({"status": "sucesso", "mensagem": f"Arquivo '{nome_arquivo}' foi criado com SUCESSO!"}), 200

    except Exception as e:
        return jsonify({"status": "erro", "mensagem": f"Erro geral: {str(e)}"}), 500

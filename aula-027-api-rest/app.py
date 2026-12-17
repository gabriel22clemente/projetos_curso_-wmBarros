# Arquivo index para iniciar o projeto no Container do Docker.
from flask import Flask, jsonify, request, send_from_directory

# Importando as Blueprints criadas (junto com o caminho do arquivo - Exemplos):
from exemplos.calculos.calculadora_python import calculadora_bp
from exemplos.condicionais.condicionais_python import condicionais_calculos_bp
# from exemplos.condicionais.media_python import media_bp
# from exemplos.laco_repeticao.laco_repeticao_python import laco_repeticao_bp
# from exemplos.colecoes.carrinho_compras_python import carrinho_compra_bp
from exemplos.gerir_arquivos.manipular_arquivo_python import arquivos_bp
from exemplos.api.cotacao_dolar_python import api_bp

# Importando as Blueprints dos Exercícios - Exercícios!
from exercicios.a_calculos.a_exercicio import exercicio_1_bp
from exercicios.a_calculos.b_exercicio import exercicio_2_bp
from exercicios.a_calculos.c_exercicio import exercicio_3_bp
from exercicios.a_calculos.d_exercicio import exercicio_4_bp
from exercicios.a_calculos.e_exercicio import exercicio_5_bp
from exercicios.b_colecoes.a_exercicio import colecoes_bp
from exercicios.b_colecoes.b_exercicio import colecoes_ganhos_bp
from exercicios.b_colecoes.c_exercicio import colecoes_login_bp
from exercicios.c_condicionais.a_exercicio import operadores_calculos_bp_1
from exercicios.c_condicionais.b_exercicio import operadores_calculos_bp_2
from exercicios.c_condicionais.c_exercicio import operadores_calculos_bp_3
from exercicios.c_condicionais.d_exercicio import operadores_calculos_bp_4
from exercicios.c_condicionais.e_exercicio import operadores_calculos_bp_5
from exercicios.d_laco_repeticao.a_exercicio import laco_repeticao_bp_1
from exercicios.d_laco_repeticao.b_exercicio import laco_repeticao_bp_2
from exercicios.e_manipular_arquivos.a_exercicio import arquivos_bp as arquivos_exercicios_bp
from exercicios.g_chamando_api_externa.a_exercicio import api_bp as api_cep_bp

# Importando as Blueprints das chamadas JavaScript (fetch) com Python.
from exercicios.f_chamadas_js_fetch_python.a_exercicio.back_end import operadores_bp as chamadas_media_bp
from exercicios.f_chamadas_js_fetch_python.b_exercicio.back_end import conversor_temperatura_bp
from exercicios.f_chamadas_js_fetch_python.c_exercicio.back_end import juros_simples_bp
from exercicios.f_chamadas_js_fetch_python.d_exercicio.back_end import estoque_bp
from exercicios.f_chamadas_js_fetch_python.e_exercicio.back_end import dividir_conta_bp

# Declarando uma Variável em Python.
app = Flask(__name__)

# Registro do arquivo Blueprint (Exemplos)!
app.register_blueprint(calculadora_bp)
app.register_blueprint(condicionais_calculos_bp)
# app.register_blueprint(media_bp)
# app.register_blueprint(laco_repeticao_bp)
# app.register_blueprint(carrinho_compra_bp)
app.register_blueprint(arquivos_bp)
app.register_blueprint(api_bp)

# Registro do arquivo Blueprint (Exercícios)!
app.register_blueprint(exercicio_1_bp)
app.register_blueprint(exercicio_2_bp)
app.register_blueprint(exercicio_3_bp)
app.register_blueprint(exercicio_4_bp)
app.register_blueprint(exercicio_5_bp)

app.register_blueprint(colecoes_bp)
app.register_blueprint(colecoes_ganhos_bp)
app.register_blueprint(colecoes_login_bp)

app.register_blueprint(operadores_calculos_bp_1)
app.register_blueprint(operadores_calculos_bp_2)
app.register_blueprint(operadores_calculos_bp_3)
app.register_blueprint(operadores_calculos_bp_4)
app.register_blueprint(operadores_calculos_bp_5)

app.register_blueprint(laco_repeticao_bp_1)
app.register_blueprint(laco_repeticao_bp_2)

app.register_blueprint(arquivos_exercicios_bp)

app.register_blueprint(api_cep_bp)

# Chamadas JavaScript (fetch) - cada exercício tem o seu prefixo!
app.register_blueprint(chamadas_media_bp, url_prefix="/chamadas/a")
app.register_blueprint(conversor_temperatura_bp, url_prefix="/chamadas/b")
app.register_blueprint(juros_simples_bp, url_prefix="/chamadas/c")
app.register_blueprint(estoque_bp, url_prefix="/chamadas/d")
app.register_blueprint(dividir_conta_bp, url_prefix="/chamadas/e")

# Liberando o acesso das páginas HTML (JavaScript) ao Python.
@app.after_request
def liberar_acesso(resposta):
    resposta.headers["Access-Control-Allow-Origin"] = "*"
    resposta.headers["Access-Control-Allow-Headers"] = "Content-Type"
    resposta.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return resposta

# ----------------------------------------
# ROTAS PRINCIPAIS
# ----------------------------------------
# def - função para retorno de uma mensagem.
# def - function nativa do python.
@app.get("/primeira-chamada")
def primeiro_teste():
    return "Projeto Flask funcionando!"

@app.get("/segunda-chamada")
def segundo_teste():
    return "Seja bem vindo(a) ao curso de Lógica de Programação com Python!"

# ----------------------------------------
# EXECUÇÃO LOCAL
# ----------------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

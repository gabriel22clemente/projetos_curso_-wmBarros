from flask import request, jsonify, Blueprint

condicionais_calculos_bp = Blueprint("condicionais_calculos", __name__)

@condicionais_calculos_bp.post("/calculadora_resposta")
def calcular():
    dados = request.get_json()
    numero1 = dados.get("n1")
    numero2 = dados.get("n2")
    operador = dados.get("op")

    if operador == "+":
        res = numero1 + numero2
    elif operador == "-":
        res = numero1 - numero2
    elif operador == "x":
        res = numero1 * numero2
    elif operador == "/":
        if numero2 == 0:
            return jsonify({"Resultado": "Não é possível dividir por ZERO!"}), 400
        res = numero1 / numero2
    else:
        res = "Operador inexistente"

    return jsonify({"Resultado" : res})

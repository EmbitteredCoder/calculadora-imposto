from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calcular", methods=["POST"])
def calcular():
    data = request.json
    salario_bruto = float(data.get("salario", 0))
    num_dependentes = int(data.get("dependentes", 0))

    deducao = num_dependentes * 189.59
    base_de_calculo = salario_bruto - deducao

    if base_de_calculo <= 1903.98:
        imposto = 0
        aliquota = "0%"
    elif base_de_calculo <= 2826.65:
        imposto = base_de_calculo * 0.075
        aliquota = "7,5%"
    elif base_de_calculo < 3751.05:
        imposto = base_de_calculo * 0.15
        aliquota = "15%"
    elif base_de_calculo <= 4664.68:
        imposto = base_de_calculo * 0.225
        aliquota = "22,5%"
    else:
        imposto = base_de_calculo * 0.275
        aliquota = "27,5%"

    return jsonify({
        "salario_bruto": salario_bruto,
        "dependentes": num_dependentes,
        "base_calculo": base_de_calculo,
        "aliquota": aliquota,
        "imposto": round(imposto, 2)
    })

if __name__ == "__main__":
    app.run(debug=True)
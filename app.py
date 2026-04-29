from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/resultado', methods=['POST'])
def resultado():
    nome = request.form['nome']
    idade = int(request.form['idade'])

    notas = [
        float(request.form['nota1']),
        float(request.form['nota2']),
        float(request.form['nota3'])
    ]

    media = sum(notas) / len(notas)

    # classificação idade
    if idade <= 12:
        categoria = "Criança"
    elif idade <= 17:
        categoria = "Adolescente"
    elif idade <= 59:
        categoria = "Adulto"
    else:
        categoria = "Idoso"

    # situação
    if media >= 7:
        situacao = "Aprovado"
    elif media >= 5:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    return render_template(
        'resultado.html',
        nome=nome,
        idade=idade,
        notas=notas,
        media=media,
        categoria=categoria,
        situacao=situacao
    )

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=10000)
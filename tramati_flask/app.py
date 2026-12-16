from datetime import datetime
from flask import Flask, render_template, request

app = Flask(__name__)


@app.context_processor
def atualizar_data():
    return {'anoAtual': datetime.now().year}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/sobre')
def sobre():
    return render_template('sobre.html')


@app.route('/servicos')
def servicos():
    return render_template('servico.html')


@app.route('/portifolio')
def portifolio():
    return render_template('portifolio.html')


@app.route('/equipe')
def equipe():
    return render_template('equipe.html')


@app.route('/contato', methods=['GET', 'POST'])
def contato():
    enviado = False
    nome = ''
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        enviado = True
    return render_template('contato.html', enviado=enviado, nome=nome)


if __name__ == '__main__':
    app.run(debug=True)

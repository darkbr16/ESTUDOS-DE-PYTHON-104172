from flask import Flask,render_template
from datetime import datetime

#carrega as funcionalidades do flask no app
app=Flask(__name__)

#atualiza as datas
@app.context_processor
def atualizar_data():
    return {'anoAtual':datetime.now().year}

#carrega a pagina index
@app.route('/')
def index():
    return render_template('index.html')

#carregar a pagina sobre
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

#carrega a pagina produto
@app.route('/produtos')
def produto():
    return render_template('produtos.html')

#carrega a pagina servicos
@app.route('/servicos')
def servicos():
    return render_template('servicos.html')


if __name__ == '__main__':
    app.run(debug=True)
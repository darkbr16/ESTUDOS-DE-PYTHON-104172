#INSTALAR UM PROGRAMA.
#pip install flask

from flask import Flask, render_template

app=Flask(__name__)

#FUNÇAO PARA CHAMAR O ARQUIVO PRINCIPAL(index.html)
@app.route('/')
def home():
    return render_template('index.html')

#O ENDEREÇO DO SITE MUDOU PARA 127.0.0.1:5000/SOBRE
@app.route('/sobre')
def sobre():
    #carrega a pagina sobre.html
    return render_template('sobre.html')

@app.route('/servicos')
def servico():
    return render_template('servicos.html')

#FUNÇAO PARA EXECUTAR O ARQUIVO PYTHON (app.py)
if __name__ == '__main__':
    app.run(debug=True)
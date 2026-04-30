from flask import Flask, render_template, request
from entidades.number import Number

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/par', methods=['POST'])
def es_par():
    try:
        num1 = int(request.form.get('value'))
        
        number = Number(num1)       
        resultado = number.es_par()
        
        return render_template('par.html', resultado = resultado)
    except(ValueError):
        return render_template('par.html', resultado = None)
    
    
if __name__ == '__main__':
    app.run()
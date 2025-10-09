from flask import Flask   #paginas web con python 
from pulp import *
app = Flask(__name__)

@app.route("/")
def resultados():
    costo_minimo = 87455600

    plantas_abiertas = {
        "B": 1,
        "C": 1,
        "D": 1,
        "E": 0
    }

    flujo_bauxita = {
        "A->D": 1666.67,
        "B->B": 40000.00,
        "B->D": 12000.00,
        "C->C": 20000.00
    }

    flujo_alumina = {
        "B->D": 1440.00,
        "B->E": 1760.00,
        "C->E": 1240.00,
        "D->D": 1060.00
    }

    return render_template('resultados.html',
                           costo_total=costo_total,
                           plantas_abiertas=plantas_abiertas,
                           flujo_bauxita=flujo_bauxita,
                           flujo_alumina=flujo_alumina)

if __name__ == '__main__':
    app.run(debug=True)
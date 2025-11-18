from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        tarros = int(request.form['tarros'])
        
        precio_unitario = 9000
        total_sin_descuento = tarros * precio_unitario
        
        if 18 <= edad <= 30:
            descuento_porcentaje = 0.15
        elif edad > 30:
            descuento_porcentaje = 0.25
        else:
            descuento_porcentaje = 0
        
        descuento_dinero = total_sin_descuento * descuento_porcentaje
        total_con_descuento = total_sin_descuento - descuento_dinero
        
        resultado = {
            'nombre': nombre,
            'total_sin_descuento': total_sin_descuento,
            'total_con_descuento': total_con_descuento,
            'descuento_dinero': int(descuento_dinero),
            'descuento_porcentaje': int(descuento_porcentaje * 100)
        }
    
    return render_template('ejercicio1.html', resultado=resultado)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None
    correcto = None
    
    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']
        
        usuarios = {
            'juan': {'password': 'admin', 'tipo': 'administrador'},
            'pepe': {'password': 'user', 'tipo': 'usuario'}
        }
        
        if usuario in usuarios and usuarios[usuario]['password'] == password:
            mensaje = f"Bienvenido {usuarios[usuario]['tipo']} {usuario}"
            correcto = True
        else:
            mensaje = "Usuario o contraseña incorrectos"
            correcto = False
    
    return render_template('ejercicio2.html', mensaje=mensaje, correcto=correcto)

if __name__ == '__main__':
    app.run(debug=True)
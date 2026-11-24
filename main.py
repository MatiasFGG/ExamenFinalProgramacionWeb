
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def inicio():
    return render_template('inicio.html')



@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    nombre = ""
    edad = ""
    tarros = ""
    total = None
    descuento = None
    total_pagar = None

    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        tarros = int(request.form['tarros'])

        total = tarros * 9000

        if edad >= 18 and edad <= 30:
            descuento = total * 0.15
        elif edad > 30:
            descuento = total * 0.25
        else:
            descuento = 0

        total_pagar = total - descuento

    return render_template('ejercicio1.html',
                           nombre=nombre,
                           edad=edad,
                           tarros=tarros,
                           total=total,
                           descuento=descuento,
                           total_pagar=total_pagar)




@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    usuario = ""
    mensaje = None

    if request.method == 'POST':
        usuario = request.form['usuario']
        contrasena = request.form['contrasena']

        if usuario == "juan" and contrasena == "admin":
            mensaje = "Bienvenido administrador juan"
        elif usuario == "pepe" and contrasena == "user":
            mensaje = "Bienvenido usuario pepe"
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template('ejercicio2.html',
                           usuario=usuario,
                           mensaje=mensaje)



if __name__ == '__main__':
    app.run()

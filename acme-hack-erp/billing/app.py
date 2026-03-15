import os
import sys
import base64

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(CURRENT_DIR)

if PARENT_DIR not in sys.path:
    sys.path.insert(0, PARENT_DIR)

from flask import Flask, render_template, request, redirect, session
from core_shared import obtener_conexion, inicializar_base_datos


app = Flask(__name__, template_folder="templates")
app.secret_key = "clave_super_secreta_123"

# Inicializar base de datos
inicializar_base_datos()


@app.route("/")
def index():

    facturas = [
        {"id": 5, "cliente": "Delta Corp"},
        {"id": 10, "cliente": "Omega Ltd"},
        {"id": 21, "cliente": "TechWorks"},
        {"id": 28, "cliente": "Nova Systems"},
    ]

    return render_template("billing_home.html", facturas=facturas)


@app.route("/factura")
def factura():

    if "usuario" not in session:
        return redirect("http://localhost:8091")

    encoded_id = request.args.get("id")

    try:
        factura_id = base64.b64decode(encoded_id).decode()
    except:
        return "Invalid invoice id"

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    # IDOR intencional
    cursor.execute(f"SELECT * FROM facturas WHERE id = {factura_id}")
    factura_data = cursor.fetchone()

    conexion.close()

    return render_template(
        "factura.html",
        factura=factura_data,
        usuario=session.get("usuario"),
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
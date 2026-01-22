from flask import Flask, render_template, request, redirect, url_for, send_file, session
from weasyprint import HTML
import uuid

app = Flask(__name__)
app.secret_key = "segredo_super_secreto"

ASOS = []

USUARIO = "admin"
SENHA = "1234"

def login_required():
    return "usuario" in session

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["usuario"]
        senha = request.form["senha"]

        if user == USUARIO and senha == SENHA:
            session["usuario"] = user
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html", erro="Usuário ou senha inválidos")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("usuario", None)
    return redirect(url_for("login"))

@app.route("/dashboard")
def dashboard():
    if not login_required():
        return redirect(url_for("login"))
    return render_template("dashboard.html", asos=ASOS)

@app.route("/novo-aso", methods=["GET", "POST"])
def novo_aso():
    if not login_required():
        return redirect(url_for("login"))

    if request.method == "POST":
        dados = request.form.to_dict(flat=False)
        dados["id"] = str(uuid.uuid4())[:8]
        ASOS.append(dados)

        html = render_template("modelo_aso.html", dados=dados)
        pdf_path = f"aso_{dados['id']}.pdf"
        HTML(string=html).write_pdf(pdf_path)
        return send_file(pdf_path, as_attachment=True)

    return render_template("novo_aso.html")

if __name__ == "__main__":
    app.run(debug=True)
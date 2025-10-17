from flask import Flask, render_template, request, send_file
import os
from main import main  # usa seu pipeline existente

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/processar", methods=["POST"])
def processar():
    tipo = request.form["tipo"]
    arquivo = request.files["arquivo"]
    caminho = os.path.join("uploads", arquivo.filename)
    arquivo.save(caminho)

    is_audio = tipo == "audio"
    main(caminho, is_audio)  # executa seu pipeline

    return send_file("ata_reuniao.pdf", as_attachment=True)

if __name__ == "__main__":
    os.makedirs("uploads", exist_ok=True)
    app.run(debug=True)

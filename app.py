from flask import Flask, jsonify

app = Flask(__name__)

Datos = { 
    "nombre":"Rene Alejandro Yuman Barco",
    "album_favorito":"This old dog - Mac DeMarco"
}

@app.route("/", methods=["GET"])
@app.route("/api/info", methods=["GET"])
def obtener_info():
    return jsonify(Datos), 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
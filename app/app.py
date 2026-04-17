from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "¡STF: API Financiera desplegada en Arch Linux mediante CI/CD Local!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)


from flask import Flask

app = Flask(__name__)

@app.route('/hello/<maara>')
def hello(maara):
    try:
        maara = int(maara)

        if maara < 0:
            return "Anna positiivinen luku!"

        tulos = "Hello world! " * maara
        return tulos

    except ValueError:
        return "Anna kokonaisluku!"

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000, use_reloader=True)

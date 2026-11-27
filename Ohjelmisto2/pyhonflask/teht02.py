from flask import Flask, request
import json

app = Flask(__name__)


@app.route('/add')
def add_word():
    english = request.args.get('en')
    finnish = request.args.get('fi')

    with open('dictionary.json', 'r') as file:
        dictionary = json.load(file)

    dictionary[english] = finnish

    with open('dictionary.json', 'w') as file:
        json.dump(dictionary, file)

    return dictionary


if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=3000)

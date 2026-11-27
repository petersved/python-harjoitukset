import json

from flask import Flask, Response

app = Flask(__name__)

@app.route('/prime_number/<number>')

def check_prime(number):
    number = int(number)

    is_prime = True

    if number < 2:
        is_prime = False

    else:
        for i in range(2, number):
            if number % i == 0:
                is_prime = False
                break

    response = {
        "Number": number,
        "isPrime": is_prime
    }

    return response

if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=3000)

#import libraries
from flask import Flask

#import python functions
import roman_numeral_converter as rnc 


app = Flask(__name__)

@app.route('/')
def hello_world():
    return {'message': 'Hello, World!'}

@app.route('/sum/<int:a>/<int:b>')
def sum_two_numbers(a, b):
    
    return {'result': a + b}

if __name__ == '__main__':
    app.run(debug=True)
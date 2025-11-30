from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route('/')

def home():
    return render_template("index.html", age=None, error=None)

@app.route('/calculate', methods=['POST'])

def calculate():
    try:
        birth_year = int(request.form['birth_year'])
        current_year = datetime.now().year
        if birth_year > current_year:
            return render_template("index.html", age=None, error="Birth year cannot be in the future")
        age = current_year - birth_year
        return render_template("index.html", age=age, error=None)
    except ValueError:
        return render_template("index.html", age=None, error="Please enter a valid year")

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "994fed6b" 
BASE_URL = "http://www.omdbapi.com/"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    movie_title = request.form['movie_title']
    params = {
        't': movie_title,
        'apikey': API_KEY
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        if data.get("Response") == "True":
            return render_template('result.html', movie=data)
        else:
            return render_template('index.html', error="Movie not found.")
    else:
        return render_template('index.html', error="API request failed.")

if __name__ == '__main__':
    app.run(debug=True)

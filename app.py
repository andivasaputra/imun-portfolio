import os
from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/static/<path:filename>')
def serve_static(filename):
    # Mencari foto di folder public/static terlebih dahulu, lalu ke folder static
    if os.path.exists(os.path.join('public', 'static', filename)):
        return send_from_directory(os.path.join('public', 'static'), filename)
    return send_from_directory('static', filename)

if __name__ == '__main__':
    app.run()

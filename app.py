from flask import Flask, jsonify
import json
import os

app = Flask(__name__)


# шлях до файлу
DATA_FILE = '/app/data/storage.json'

def load_data():
    # перевіряю, чи існує файл, і читаю з нього
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    # якщо файлу ще немає, повертаю початкові нулі
    return {"cats": 0, "dogs": 0}

def save_data(data):
    # зберігаю поточний стан голосування у файл
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f)

@app.route('/')
def home():
    return "Voting app. Use /stats or POST /vote/cats or /vote/dogs"

@app.route('/vote/<pet>', methods=['POST'])
def vote(pet):
    pet = pet.lower()
    # валідація (голосування тільки за котів або собак)
    if pet not in ['cats', 'dogs']:
        return "Only cats or dogs allowed", 400
    
    data = load_data()
    data[pet] += 1
    save_data(data)
    
    return jsonify(data)

@app.route('/stats', methods=['GET'])
def stats():
    #  повертаю статистику у форматі JSON
    return jsonify(load_data())

if __name__ == '__main__':
    # запускаю сервер
    app.run(host='0.0.0.0', port=5000)
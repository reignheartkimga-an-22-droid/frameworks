from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
cat_tasks = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/cats', methods=['GET'])
def get_tasks():
    return jsonify(cat_tasks)

@app.route('/api/cats', methods=['POST'])
def add_task():
    data = request.get_json()
    cat_tasks.append({'task': data['task']})
    return jsonify({'message': 'Meow! Task added'}), 201

@app.route('/api/cats/<int:index>', methods=['DELETE'])
def delete_task(index):
    if 0 <= index < len(cat_tasks):
        cat_tasks.pop(index)
        return jsonify({'message': 'Purrfect! Task deleted'})
    return jsonify({'error': 'Invalid index'}), 400

if __name__ == '__main__':
    app.run(debug=True)

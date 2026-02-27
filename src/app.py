from flask import Flask, jsonify, request
import os

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "DeploymentTest API", "version": "1.0.0"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

@app.route('/api/data')
def get_data():
    return jsonify({
        "data": [1, 2, 3, 4, 5],
        "source": "DeploymentTest"
    })

@app.route('/api/process', methods=['POST'])
def process_data():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    # Simple processing
    result = {
        "input_length": len(str(data)),
        "processed": True,
        "timestamp": "2024-01-01T00:00:00Z"
    }
    return jsonify(result)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)

from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return "Fubi Game Platform Backend is running."

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    prompt = data.get('prompt', '')
    task = data.get('task', '')

    if task == 'game':
        return jsonify({
            'status': 'success',
            'message': f'Game generated successfully for prompt: {prompt}',
            'download_url': '/mock_game.zip'
        })
    elif task == 'video':
        return jsonify({
            'status': 'success',
            'message': f'Video generated successfully for prompt: {prompt}',
            'video_url': '/mock_video.mp4'
        })
    else:
        return jsonify({'status': 'error', 'message': 'Invalid task'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

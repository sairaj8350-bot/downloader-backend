from flask import Flask, request, jsonify
from flask_cors import CORS
import yt_dlp

app = Flask(__name__)
CORS(app)

@app.route('/get-link', methods=['GET'])
def get_download_link():
    video_url = request.args.get('url')
    
    if not video_url:
        return jsonify({'error': 'Oops! URL missing.'}), 400

    try:
        ydl_opts = {'format': 'best', 'quiet': True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)
            
            return jsonify({
                'title': info.get('title'),
                'download_url': info.get('url')
            })
    except Exception as e:
        return jsonify({'error': 'Could not extract link. Make sure the URL is correct.'}), 500

if __name__ == '__main__':
    app.run(debug=True)

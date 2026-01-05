from flask import Flask, send_from_directory
import os

app = Flask(__name__, static_folder='static', static_url_path='')
app.secret_key = 'kimetsu-no-yaiba-kuku-adventure-secret-key-2026'

# ルートをインポート
from routes.game import game_bp

# ブループリントを登録
app.register_blueprint(game_bp, url_prefix='/api/game')

@app.route('/')
def index():
    """トップページ"""
    index_path = os.path.join(app.static_folder, 'index.html')
    if os.path.exists(index_path):
        return send_from_directory(app.static_folder, 'index.html')
    else:
        return "index.html not found", 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003, debug=True)

from flask import Flask, render_template, request, jsonify, session
import json, os, socket
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'mgb-secret-key-change-this-2026'

DATA_FILE     = os.path.join(os.path.dirname(__file__), 'data.json')
PASSWORD_FILE = os.path.join(os.path.dirname(__file__), 'password.json')

DEFAULT_PASSWORD = 'MedicineBoard2026'

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

def load_password():
    if not os.path.exists(PASSWORD_FILE):
        save_password(DEFAULT_PASSWORD)
        return DEFAULT_PASSWORD
    with open(PASSWORD_FILE, 'r') as f:
        return json.load(f).get('password', DEFAULT_PASSWORD)

def save_password(new_password):
    with open(PASSWORD_FILE, 'w') as f:
        json.dump({'password': new_password}, f, indent=2)

def default_data():
    return {
        "board_date": datetime.today().strftime('%Y-%m-%d'),
        "equipment": [],
        "fehr_tasks": [],
        "hr": {"incoming": [], "outgoing": [], "recruitment": []},
        "ongoing": {"ongoing": [], "parking": []},
        "upcoming": [],
        "kudos": [],
        "contracts": []
    }

def load_data():
    if not os.path.exists(DATA_FILE):
        d = default_data()
        save_data(d)
        return d
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.route('/')
def index():
    ip = get_local_ip()
    share_url = f"http://{ip}:5001"
    return render_template('index.html',
        is_admin=session.get('is_admin', False),
        share_url=share_url)

@app.route('/manifest.json')
def manifest():
    data = {
        "name": "Medicine Gemba Board",
        "short_name": "Gemba Board",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#f0f4f8",
        "theme_color": "#002868",
        "icons": [
            {"src": "/static/icon.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/static/icon.png", "sizes": "512x512", "type": "image/png"}
        ]
    }
    return app.response_class(json.dumps(data), mimetype='application/json')

@app.route('/api/login', methods=['POST'])
def login():
    if request.json.get('password') == load_password():
        session['is_admin'] = True
        return jsonify({'success': True})
    return jsonify({'success': False, 'error': 'Invalid password'})

@app.route('/api/logout', methods=['POST'])
def logout():
    session.pop('is_admin', None)
    return jsonify({'success': True})

@app.route('/api/change-password', methods=['POST'])
def change_password():
    if not session.get('is_admin'):
        return jsonify({'error': 'Unauthorized'}), 401
    current = request.json.get('current')
    new_pw  = request.json.get('new_password')
    confirm = request.json.get('confirm')
    if current != load_password():
        return jsonify({'success': False, 'error': 'Current password is incorrect'})
    if not new_pw or len(new_pw) < 6:
        return jsonify({'success': False, 'error': 'New password must be at least 6 characters'})
    if new_pw != confirm:
        return jsonify({'success': False, 'error': 'Passwords do not match'})
    save_password(new_pw)
    return jsonify({'success': True})

@app.route('/api/data')
def get_data():
    return jsonify(load_data())

@app.route('/api/save', methods=['POST'])
def save():
    if not session.get('is_admin'):
        return jsonify({'error': 'Unauthorized'}), 401
    try:
        save_data(request.json)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    ip = get_local_ip()
    print("\n" + "="*55)
    print("  Medicine Gemba Board is running!")
    print("  " + "-"*51)
    print(f"  This computer  : http://localhost:5001")
    print(f"  Share with team: http://{ip}:5001")
    print("="*55 + "\n")
    app.run(host='0.0.0.0', port=5001, debug=False)

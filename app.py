import os
from flask import Flask, render_template, redirect, url_for, session, jsonify
from authlib.integrations.flask_client import OAuth
from functools import wraps
from dotenv import load_dotenv
from data.company_data import get_all_companies, get_company

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'ctfs-market-secret-dev-2024')

DEMO_MODE = not (os.environ.get('GOOGLE_CLIENT_ID') and os.environ.get('GOOGLE_CLIENT_SECRET'))

oauth = OAuth(app)
if not DEMO_MODE:
    google = oauth.register(
        name='google',
        client_id=os.environ.get('GOOGLE_CLIENT_ID'),
        client_secret=os.environ.get('GOOGLE_CLIENT_SECRET'),
        server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
        client_kwargs={'scope': 'openid email profile'}
    )


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


@app.route('/')
def index():
    return redirect(url_for('companies') if 'user' in session else url_for('login'))


@app.route('/login')
def login():
    if 'user' in session:
        return redirect(url_for('companies'))
    return render_template('login.html', demo_mode=DEMO_MODE)


@app.route('/auth/google')
def auth_google():
    if DEMO_MODE:
        session['user'] = {
            'name': 'CTF Trader',
            'email': 'trader@ctfsmarket.com',
            'picture': None
        }
        return redirect(url_for('companies'))
    redirect_uri = url_for('auth_google_callback', _external=True)
    return google.authorize_redirect(redirect_uri)


@app.route('/auth/google/callback')
def auth_google_callback():
    if DEMO_MODE:
        return redirect(url_for('companies'))
    token = google.authorize_access_token()
    user_info = token.get('userinfo')
    session['user'] = {
        'name': user_info['name'],
        'email': user_info['email'],
        'picture': user_info.get('picture', '')
    }
    return redirect(url_for('companies'))


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


@app.route('/companies')
@login_required
def companies():
    all_companies = sorted(get_all_companies(), key=lambda x: x['name'])
    return render_template('companies.html', companies=all_companies, user=session['user'])


@app.route('/company/<ticker>')
@login_required
def company_detail(ticker):
    company = get_company(ticker.upper())
    if not company:
        return redirect(url_for('companies'))
    return render_template('dashboard.html', company=company, user=session['user'])


@app.route('/api/company/<ticker>')
@login_required
def api_company(ticker):
    company = get_company(ticker.upper())
    if not company:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(company)


if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')

from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# Configure SQLite Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///matches.db'
app.config['SECRET_KEY'] = 'mysecret'
db = SQLAlchemy(app)

# Match Model
class Match(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    embed_url = db.Column(db.String(500), nullable=False)

# Home page - show matches
@app.route('/')
def index():
    matches = Match.query.all()
    return render_template('index.html', matches=matches)

# Match page
@app.route('/match/<int:match_id>')
def match(match_id):
    m = Match.query.get_or_404(match_id)
    return render_template('match.html', match=m)

# Admin - add and delete matches
@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        title = request.form['title']
        embed_url = request.form['embed_url']
        new_match = Match(title=title, embed_url=embed_url)
        db.session.add(new_match)
        db.session.commit()
        return redirect(url_for('admin'))

    matches = Match.query.all()
    return render_template('admin.html', matches=matches)

@app.route('/delete/<int:match_id>', methods=['POST'])
def delete(match_id):
    match = Match.query.get_or_404(match_id)
    db.session.delete(match)
    db.session.commit()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)
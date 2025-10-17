from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///movie.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Movie Model
class Movie(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    genre = db.Column(db.String(50), nullable=False)
    watched = db.Column(db.String(20), nullable=False)
    rating = db.Column(db.Integer, nullable=False)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    movies = Movie.query.all()
    return render_template('index.html', movies=movies)

@app.route('/add_movie', methods=['POST'])
def add_movie():
    title = request.form['title']
    genre = request.form['genre']
    watched = request.form['watched']
    rating = request.form['rating']

    new_movie = Movie(title=title, genre=genre, watched=watched, rating=rating)
    db.session.add(new_movie)
    db.session.commit()

    return redirect(url_for('index'))  # Redirect to the homepage to view the updated list

# Route to handle editing a movie
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_movie(id):
    movie = Movie.query.get(id)  # Fetch the movie by ID

    if request.method == 'POST':  # If the form is submitted (POST request)
        movie.title = request.form['title']
        movie.genre = request.form['genre']
        movie.watched = request.form['watched']
        movie.rating = request.form['rating']
        db.session.commit()  # Commit changes to the database
        return redirect(url_for('index'))  # Redirect to the homepage

    return render_template('edit.html', movie=movie)  # Render the edit page with movie details

# Route to handle deleting a movie
@app.route('/delete/<int:id>', methods=['GET'])
def delete_movie(id):
    movie = Movie.query.get(id)  # Fetch the movie by ID
    db.session.delete(movie)  # Delete the movie from the database
    db.session.commit()  # Commit changes to the database
    return redirect(url_for('index'))  # Redirect to the homepage

if __name__ == "__main__":
    app.run(debug=True)  # Run the Flask application in debug mode
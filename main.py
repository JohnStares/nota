from __future__ import annotations

# Import all the dependencies required
from flask import Flask, render_template, request, url_for, redirect, flash
from flask_login import LoginManager, login_user, login_required, logout_user, UserMixin, current_user
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash

from datetime import datetime

# Initialize Flask app
app = Flask(__name__)

# Initialize extensions that the flasj aoo will require
db = SQLAlchemy()
login = LoginManager(app=app)
migrate = Migrate(app, db)

# Set the secrete key for the application
app.secret_key = "Something very secrete over here"
# Tell the the database its type and give it a name
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///note.db"

# A lazy way of initializing db
db.init_app(app)

# Create database models fpr users im form of a python class
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    email = db.Column(db.String(200), unique=True)
    password = db.Column(db.String(300))
    created_at = db.Column(db.DateTime, default=datetime.today())

    def hash_password(self, password: str) -> None:
        """
        Hashes a user password

        Args:
            password (str): The password to be hashed
        """
        self.password = generate_password_hash(password=password)

    def check_hashed_password(self, password: str) -> bool:
        """
        This checks if a password matches the hashed password stored in the databse

        Args:
            password (str): The password you want to check

        Returns:
            bool: True if the password matches else False
        """

        return check_password_hash(self.password, password)
    

# Create a database model for note that belongs to each user
class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    title = db.Column(db.String(100))
    note = db.Column(db.String(1000))
    created_at = db.Column(db.DateTime, default=datetime.today())


# A helper function that helps the login manager knows how to load up a user when neccessary
@login.user_loader
def load_user(id: int) -> User | None:
    """
    This returns a user from the databse using the users id

    Args:
        id (int): The users id

    Returns:
        User | None: A User object if found or None
    """
    return db.session.get(User, id)

# Set a trigger that pushed accounts that are not logged in to the sign in page and a message also
login.login_view = "sign_in"
login.login_message = "You needs to be logged in to access this page"

# The Sign up route
@app.route("/sign-up", methods=["GET", "POST"])
def sign_up():
    """
    A endpoint that servers sign up html page, and handles sign up request
    """
    if request.method == "POST":
        # Grab the request data from the html form
        data = request.form

        data_to_save = {}

        # Validate the data
        # Ensure first_name, email, password and last_name are all strings
        for key in data:
            if not isinstance(data[key], str):
                flash(f"{data[key]} must be a string", "error")
                return render_template("signup.html")
            
            if key == "confirm_password":
                continue
            
            data_to_save[key] = data[key]
            
         # Ensure that email is valid
        if "@" not in data["email"]:
            flash("Please provide a valid email address", "error")
            return render_template("signup.html")
        
        # Check if password and conform password matches
        if data["password"] != data["confirm_password"]:
            flash("Password does not match", "error")
            return render_template("signup.html")

        # Save data to the database
        user = User(**data_to_save)

        # Hash the users password
        user.hash_password(data["password"])
        db.session.add(user)

        # Commit the changes to the databse
        db.session.commit()

        # Flash to user that registration was successfull
        flash("Registration successfull", "success")
        
        # Redirect to the sign in page
        return redirect(url_for("sign_in"))

    return render_template("signup.html")

# The Sign in route
@app.route("/sign-in", methods=["GET", "POST"])
def sign_in():
    """
    A endpoint that servers sign in html page, and handles sign in request
    """
    if request.method == "POST":
        # Grab the request data from the html form
        data = request.form

        # Check if the user exist in the database
        user = db.session.query(User).filter(User.email == data["email"]).first()

        # Checks if user is None and handles it accordingly
        if user is None:
            flash("email or password is incorrect", "warning")
            return render_template("signin.html")
        
        # If user is not None check if the password matches
        if not user.check_hashed_password(data["password"]):
            flash("email or password is incorrect", "warning")
            return render_template("signin.html")
        
        # Login the user
        login_user(user)
        flash("Login successfull", "success")

        # Redirect to the home page
        return redirect(url_for("home"))

    # sends the sign in page opon GET request
    return render_template("signin.html")

# The home page route
@app.route("/", methods=["GET", "POST",])
@login_required
def home():
    """
    A endpoint that servers home page html page, and serves the home page and also handles note request
    """
    if request.method == "POST":
        # This handles the posting of notes
        # Grab the request data from the html form
        data = request.form
    
        # Add data to the database and commit
        note = Note(**data, user_id=current_user.id)
        db.session.add(note)
        db.session.commit()

        flash("Note created", "success")
        return redirect(url_for("home"))

    # Grabs all the note relating to the current user logged in and sends it to the frontend
    notes = db.session.query(Note).filter(Note.user_id == current_user.id).all()

    # Renders a home html to the frontend with existing notes from the daatabase
    return render_template("home.html", notes=notes)

# The edit note route
@app.route("/edit-note/<int:note_id>", methods=["GET", "POST"])
@login_required
def edit_note(note_id):
    """
    A endpoint that servers and handles editing of notes
    """
    # Grab the details of the exact note using the note id
    note = db.session.get(Note, note_id)

    if request.method == "POST":
        # Grab the request data from the html form
        data = request.form

        # Modify the previous note content with the new ones
        note.title = data["title"]
        note.note = data["note"]

        # Save the changes to the database
        db.session.commit()

        # Redirect back to the home page
        return redirect(url_for("home"))

    # Render an edit html page along side the note object that you want to edit
    return render_template("edit.html", note=note)

# The delete note route
@app.route("/delete-note/<int:note_id>", methods=["POST"])
@login_required
def delete_note(note_id):
    """
    A endpoint that handles deleting of notes
    """
    # Fetch the note from the database using the notes ID
    note = db.session.get(Note, note_id)

    # Delete and commit the changes
    db.session.delete(note)
    db.session.commit()

    # Redirect back to the home page
    return redirect(url_for("home"))

# The logout route
@app.route("/logout", methods=["POST"])
@login_required
def logout():
    """
    A endpoint that logs users out
    """
    # Logout the user
    logout_user()

    # Return to the sign in page
    return redirect(url_for("sign_in"))

# A way to run this scripts only if is is being called directly.
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
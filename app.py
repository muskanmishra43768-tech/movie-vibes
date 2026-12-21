from flask import (
    Flask,
    render_template,
    redirect,
    url_for,
    flash,
    request
)

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)

from config import Config
from models import db, User


# Flask Application
app = Flask(__name__)

# Load Configuration
app.config.from_object(Config)


# Initialize Database
db.init_app(app)


# Initialize Login Manager
login_manager = LoginManager()
login_manager.init_app(app)

login_manager.login_view = "login"
login_manager.login_message = "Please login to access this page."


# Load Logged-in User
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# Create Database Tables
with app.app_context():
    db.create_all()


# Home Page
@app.route("/")
def index():
    return render_template("index.html")


# Registration Page
@app.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        full_name = request.form.get("full_name", "").strip()
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not all([full_name, username, email, password, confirm_password]):
            flash("Please fill in all fields.", "danger")
            return redirect(url_for("register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "danger")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return redirect(url_for("register"))

        existing_user = User.query.filter(
            (User.username == username) |
            (User.email == email)
        ).first()

        if existing_user:
            flash("Username or email already exists.", "danger")
            return redirect(url_for("register"))

        new_user = User(
            full_name=full_name,
            username=username,
            email=email
        )

        new_user.set_password(password)

        try:
            db.session.add(new_user)
            db.session.commit()

            flash("Account created successfully! Please login.", "success")
            return redirect(url_for("login"))

        except Exception:
            db.session.rollback()
            flash("Something went wrong. Please try again.", "danger")

    return render_template("auth/register.html")


# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):

            login_user(user)

            flash("Welcome back to Movie Vibes!", "success")

            next_page = request.args.get("next")

            if next_page and next_page.startswith("/") and not next_page.startswith("//"):
                return redirect(next_page)

            return redirect(url_for("dashboard"))

        flash("Invalid username or password.", "danger")

    return render_template("auth/login.html")


# Logout
@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash("You have been logged out successfully.", "success")

    return redirect(url_for("login"))


# User Dashboard
@app.route("/dashboard")
@login_required
def dashboard():

    return render_template(
        "dashboard/dashboard.html",
        user=current_user
    )


# User Profile
@app.route("/profile")
@login_required
def profile():

    return render_template(
        "dashboard/profile.html",
        user=current_user
    )


# Explore Movies
@app.route("/explore")
@login_required
def explore():

    return render_template("explore.html")


# Top Movies
@app.route("/top-movies")
@login_required
def top_movies():

    return render_template("top_movies.html")


# Similar Movies
@app.route("/similar-movies")
@login_required
def similar_movies():

    return render_template("similar_movies.html")


# Personalized Recommendations
@app.route("/recommendations")
@login_required
def user_recommendation():

    return render_template("user_recommendation.html")


# Model Evaluation
@app.route("/evaluation")
@login_required
def evaluation():

    return render_template("evaluation.html")


# Application Error Handler
@app.errorhandler(404)
def page_not_found(error):

    return "404 - Page Not Found", 404


# Run Application
if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
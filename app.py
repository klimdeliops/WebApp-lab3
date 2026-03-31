from flask import Flask, render_template, redirect, url_for, request, session, flash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

app = Flask(__name__)
app.secret_key = "supersecretkey"

# ==============================
# Flask-Login настройка
# ==============================
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login" 

# ==============================
# Пользователь (захардкожен)
# ==============================
class User(UserMixin):
    def __init__(self, id):
        self.id = id

users = {
    "user": {"password": "qwerty"}
}

@login_manager.user_loader
def load_user(user_id):
    if user_id in users:
        return User(user_id)
    return None

# ==============================
# Главная страница
# ==============================
@app.route("/")
def index():
    return render_template("index.html")

# ==============================
# Счётчик посещений
# ==============================
@app.route("/counter")
def counter():
    if "visits" in session:
        session["visits"] += 1
    else:
        session["visits"] = 1

    return render_template("counter.html", visits=session["visits"])

# ==============================
# Логин
# ==============================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        remember = request.form.get("remember")

        if username in users and users[username]["password"] == password:
            user = User(username)
            login_user(user, remember=bool(remember))

            flash("Успешный вход!", "success")

            next_page = request.args.get("next")
            return redirect(next_page or url_for("index"))
        else:
            flash("Неверный логин или пароль", "danger")

    return render_template("login.html")

# ==============================
# Логаут
# ==============================
@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Вы вышли из системы", "info")
    return redirect(url_for("index"))

# ==============================
# Секретная страница
# ==============================
@app.route("/secret")
@login_required
def secret():
    return render_template("secret.html")

# ==============================
# Запуск
# ==============================
if __name__ == "__main__":
    app.run(debug=True)
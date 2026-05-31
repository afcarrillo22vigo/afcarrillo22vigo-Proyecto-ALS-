import flask
import flask_login
import sirope
from model.userdto import UserDto

auth_bp = flask.blueprints.Blueprint("auth", __name__, url_prefix="/auth")
srp = sirope.Sirope()

@auth_bp.route("/login", methods=["POST"])
def login():
    email = flask.request.form.get("edEmail")
    password = flask.request.form.get("edPassword")

    if not email or not password:
        flask.flash("Faltan datos de acceso.")
        return flask.redirect("/")

    usr = UserDto.find(srp, email)
    
    if not usr:
        usr = UserDto(email, password)
        srp.save(usr)
        flask.flash(f"Usuario {email} registrado correctamente.")
    elif not usr.chk_password(password):
        flask.flash("Contraseña incorrecta.")
        return flask.redirect("/")
    
    flask_login.login_user(usr)
    flask.flash(f"Bienvenido, {email}.")
    return flask.redirect("/")

@auth_bp.route("/logout")
def logout():
    flask_login.logout_user()
    flask.flash("Sesión cerrada.")
    return flask.redirect("/")
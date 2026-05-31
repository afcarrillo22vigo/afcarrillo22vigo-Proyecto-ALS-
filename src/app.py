import flask
import sirope
import flask_login
from model.userdto import UserDto
import views.inmuebles_view as inmuebles_view 
import views.auth_view as auth_view 

def create_app():
    fapp = flask.Flask(__name__)
    fapp.secret_key = "clave-secreta-inmobiliaria"
    syrp = sirope.Sirope()
    
    lmanager = flask_login.LoginManager()
    lmanager.init_app(fapp)

    fapp.register_blueprint(inmuebles_view.inmuebles_bp)
    fapp.register_blueprint(auth_view.auth_bp)

    return fapp, syrp, lmanager

app, srp, lm = create_app()

@lm.user_loader
def user_loader(email):
    return UserDto.find(srp, email)

@app.route('/')
def get_index():
    return flask.redirect("/inmuebles/")

if __name__ == '__main__':
    app.run(debug=True)
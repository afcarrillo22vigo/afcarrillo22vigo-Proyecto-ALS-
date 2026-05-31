import flask
import flask_login
import sirope
from model.inmuebledto import InmuebleDto
from model.contratodto import ContratoDto
from model.incidenciadto import IncidenciaDto

def get_inmuebles_blprint():
    inmuebles_bp = flask.blueprints.Blueprint("inmuebles", __name__,
                                              url_prefix="/inmuebles",
                                              template_folder="../templates",
                                              static_folder="../static")
    srp = sirope.Sirope()
    return inmuebles_bp, srp

inmuebles_bp, srp = get_inmuebles_blprint()

@inmuebles_bp.route("/")
def lista_inmuebles():
    inmuebles_data = []
    for inm in srp.load_all(InmuebleDto):
        safe_oid = srp.safe_from_oid(inm.__oid__) # generacion del id
        inmuebles_data.append((inm, safe_oid))
        
    sust = {"inmuebles_data": inmuebles_data}
    return flask.render_template("inmuebles.html", **sust)

@inmuebles_bp.route("/add", methods=["POST"])
@flask_login.login_required
def add_inmueble():
    direccion = flask.request.form.get("edDireccion")
    tipo = flask.request.form.get("edTipo")
    precio = flask.request.form.get("edPrecio")
    descripcion = flask.request.form.get("edDescripcion")

    if not direccion or not precio:
        flask.flash("Faltan datos obligatorios.")
        return flask.redirect("/inmuebles/")

    try:
        precio_float = float(precio)
        if precio_float < 0:
            flask.flash("El precio mensual no puede ser un número negativo.")
            return flask.redirect("/inmuebles/")
            
    except ValueError:
        flask.flash("El precio debe ser numérico.")
        return flask.redirect("/inmuebles/")

    nuevo_inmueble = InmuebleDto(direccion, tipo, precio_float, descripcion)
    srp.save(nuevo_inmueble)
    flask.flash("Inmueble guardado correctamente.")
    return flask.redirect("/inmuebles/")


@inmuebles_bp.route("/<safe_oid>")
def detalle_inmueble(safe_oid):
    oid = srp.oid_from_safe(safe_oid)
    inmueble = srp.load(oid)

    contratos = list(srp.multi_load(inmueble.contratos_oids))
    incidencias = list(srp.multi_load(inmueble.incidencias_oids))

    sust = {
        "inmueble": inmueble,
        "contratos": contratos,
        "incidencias": incidencias,
        "safe_oid": safe_oid
    }
    return flask.render_template("detalle.html", **sust)

@inmuebles_bp.route("/<safe_oid>/add_contrato", methods=["POST"])
@flask_login.login_required
def add_contrato(safe_oid):
    inquilino = flask.request.form.get("edInquilino")
    fecha = flask.request.form.get("edFecha")
    fianza = flask.request.form.get("edFianza")
    
    if not inquilino or not fecha or not fianza:
        flask.flash("Todos los datos del contrato son obligatorios.")
        return flask.redirect(f"/inmuebles/{safe_oid}")
    
    try:
        precio_fianza = float(fianza)
        if precio_fianza < 0:
            flask.flash("La fianza no puede ser un número negativo.")
            return flask.redirect("/inmuebles/{safe_oid}")
    except ValueError:
        flask.flash("Error: La fianza debe ser un valor numérico válido.")
        return flask.redirect("/inmuebles/{safe_oid}")
        
    nuevo_contrato = ContratoDto(inquilino, fecha, precio_fianza)
    contrato_oid = srp.save(nuevo_contrato)
    
    inmueble_oid = srp.oid_from_safe(safe_oid)
    inmueble = srp.load(inmueble_oid)
    inmueble.add_contrato_oid(contrato_oid)
    srp.save(inmueble)
    
    flask.flash("Contrato añadido con éxito.")
    return flask.redirect(f"/inmuebles/{safe_oid}")

@inmuebles_bp.route("/<safe_oid>/delete", methods=["POST"])
@flask_login.login_required
def delete_inmueble(safe_oid):
    oid = srp.oid_from_safe(safe_oid)
    inmueble = srp.load(oid)
    
    if len(inmueble.contratos_oids) > 0:
        flask.flash("Error de integridad: No se puede eliminar un inmueble con contratos.")
        return flask.redirect(f"/inmuebles/{safe_oid}")
        
    for inc_oid in inmueble.incidencias_oids:
        srp.delete(inc_oid)
        
    srp.delete(oid)
    flask.flash("Inmueble y su historial eliminados correctamente.")
    return flask.redirect("/inmuebles/")

@inmuebles_bp.route("/<safe_oid>/add_incidencia", methods=["POST"])
@flask_login.login_required
def add_incidencia(safe_oid):
    descripcion = flask.request.form.get("edDescripcion")

    if not descripcion:
        flask.flash("La descripción de la avería es obligatoria.")
        return flask.redirect(f"/inmuebles/{safe_oid}")

    nueva_incidencia = IncidenciaDto(descripcion)
    incidencia_oid = srp.save(nueva_incidencia)

    inmueble_oid = srp.oid_from_safe(safe_oid)
    inmueble = srp.load(inmueble_oid)
    inmueble.add_incidencia_oid(incidencia_oid)
    srp.save(inmueble)

    flask.flash("Incidencia reportada correctamente.")
    return flask.redirect(f"/inmuebles/{safe_oid}")
import json, sys
ADMIN = sys.argv[1]
K = "auth.token.email.toLowerCase().replace('.', ',')"
def build(R):
    me = f"root.child('{R}/access/' + {K}).val()"
    member = f"(auth != null && auth.token.email_verified == true && ({me} != null || auth.token.email.toLowerCase() == '{ADMIN}'))"
    admin = f"(auth != null && auth.token.email_verified == true && (auth.token.email.toLowerCase() == '{ADMIN}' || root.child('{R}/admins/' + {K}).val() == true))"
    gerente = f"(root.child('{R}/people/' + {me} + '/titulo').val() == 'gerente')"
    adminOf = f"root.child('{R}/people/' + {me} + '/adminOf').val()"
    def over(v):  # me can manage person v
        return (f"({v} == {me} || root.child('{R}/people/' + {v} + '/parent').val() == {me} || "
                f"({adminOf} != null && {adminOf} != '' && ({v} == {adminOf} || root.child('{R}/people/' + {v} + '/parent').val() == {adminOf})))")
    boss = f"({admin} || ({member} && {gerente}))"
    titulo = f"root.child('{R}/people/' + {me} + '/titulo').val()"
    promo = f"({titulo} == 'promotor' || {titulo} == 'lider_prom')"
    staff = f"({member} && !{promo})"
    same = lambda f: f"newData.child('{f}').val() == data.child('{f}').val()"
    return {
        ".read": f"{admin} || {staff}",
        "access": {".write": admin, "$k": {".read": f"auth != null && $k == {K}"}},
        "admins": {".write": admin},
        "pins": {".write": False},
        "people": {".read": member, "$pid": {".write":
            f"{boss} || ({member} && $pid == {me} && {same('titulo')} && {same('adminOf')} && {same('email')} && {same('removed')}) || "
            f"({member} && $pid != {me} && (data.child('parent').val() == {me} || newData.child('parent').val() == {me}) && newData.child('titulo').val() != 'gerente' && {same('adminOf')} && {same('email')})"}},
        "leads": {"$uid": {".write": f"{boss} || ({member} && {over('$uid')})",
            "$lid": {".write": f"{member} && !data.exists() && newData.child('fuente').val() == 'D2D' && newData.child('puertaId').exists() && newData.child('uid').val() == $uid"}}},
        "d2d": {".read": member, ".write": member},
        "d2dstatus": {".read": member, ".write": member},
        "events": {"$uid": {".write": f"{boss} || ({member} && {over('$uid')})",
            "$eid": {".write": f"{member} && !data.exists() && newData.child('porConfirmar').val() == true && newData.child('puertaId').exists() && newData.child('uid').val() == $uid"}}},
        "d2dcita": {".read": member, ".write": member},
        "goals": {".write": staff},
        "config": {"levels": {"$uid": {".write": f"{boss} || ({member} && $uid != {me} && {over('$uid')})"}}, "comision": {".write": admin}},
        # Conteo de llamadas (public/llamadas): los números los leen todos (ranking); los clientes, solo la persona, su líder y boss.
        "llamadas": {
            "dias": {".read": member, "$fecha": {"$uid": {".write": f"{boss} || ({member} && {over('$uid')})"}}},
            "metas": {".read": member, "$uid": {".write": f"{boss} || ({member} && {over('$uid')})"}},
            "clientes": {"$uid": {".read": f"{boss} || ({member} && {over('$uid')})", ".write": f"{boss} || ({member} && {over('$uid')})"}},
        },
    }
# Herramienta de orientación (public/orientacion): cada persona guarda sus propias orientaciones; solo ella las lee y escribe.
_me = f"root.child('leadsapp/access/' + {K}).val()"
_member = f"(auth != null && auth.token.email_verified == true && ({_me} != null || auth.token.email.toLowerCase() == '{ADMIN}'))"
_own = f"auth.uid == $uid && {_member}"
ORIENT = {"$uid": {".read": _own, ".write": _own}}
# Calculadora EcoFlow (public/ecoflow): el catálogo de precios lo lee cualquiera (la página abre sin login) y solo el admin lo cambia.
# Los estimados guardados son de cada persona, igual que las orientaciones.
_admin = f"(auth != null && auth.token.email_verified == true && (auth.token.email.toLowerCase() == '{ADMIN}' || root.child('leadsapp/admins/' + {K}).val() == true))"
ECO = {"catalogo": {".read": True, ".write": _admin}, "estimados": {"$uid": {".read": _own, ".write": _own}}}
print(json.dumps({"rules": {".read": False, ".write": False, "leadsapp": build("leadsapp"), "prueba": build("prueba"), "orientaciones": ORIENT, "ecoflow": ECO}}, indent=2))

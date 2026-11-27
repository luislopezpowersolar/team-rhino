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
    same = lambda f: f"newData.child('{f}').val() == data.child('{f}').val()"
    return {
        ".read": member,
        "access": {".write": admin},
        "admins": {".write": admin},
        "pins": {".write": False},
        "people": {"$pid": {".write":
            f"{boss} || ({member} && $pid == {me} && {same('titulo')} && {same('adminOf')} && {same('email')} && {same('removed')}) || "
            f"({member} && $pid != {me} && (data.child('parent').val() == {me} || newData.child('parent').val() == {me}) && newData.child('titulo').val() != 'gerente' && {same('adminOf')} && {same('email')})"}},
        "leads": {"$uid": {".write": f"{boss} || ({member} && {over('$uid')})",
            "$lid": {".write": f"{member} && !data.exists() && newData.child('fuente').val() == 'D2D' && newData.child('puertaId').exists() && newData.child('uid').val() == $uid"}}},
        "d2d": {".write": member},
        "events": {"$uid": {".write": f"{boss} || ({member} && {over('$uid')})"}},
        "goals": {".write": member},
        "config": {"levels": {"$uid": {".write": f"{boss} || ({member} && $uid != {me} && {over('$uid')})"}}},
    }
print(json.dumps({"rules": {".read": False, ".write": False, "leadsapp": build("leadsapp"), "prueba": build("prueba")}}, indent=2))

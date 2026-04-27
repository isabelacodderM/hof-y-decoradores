def require_auth (func):
    def wrapper (user):
        if user.lower() == 'admin':
            return func (user)
        else:
            return 'Acceso denegado'
    return wrapper

@require_auth
def admin_dashboard(user):
    return f'bienvenido al panel, {user}'

print (admin_dashboard('Andres'))
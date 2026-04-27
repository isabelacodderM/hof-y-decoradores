def require_auth(func):
    def wrapper(user):
        if user.lower() == 'admin':
            return func(user)
        elif user.lower() == 'supervisor':
            return func(user)
        else: 
            return 'acceso denegado'
    return wrapper


def admin_dashboard(user):
    return f'Bievenido al panel, {user}'

auth_view_dashboard = require_auth(admin_dashboard)

print(auth_view_dashboard('Admin'))
print(auth_view_dashboard('Andres'))
print(auth_view_dashboard('SUpervisor'))

print (admin_dashboard('Andres'))
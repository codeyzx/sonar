# services/auth.py

ADMIN_PASSWORD = "admin123"          # hardcoded password

def authenticate(username, password, role=None):
    status = "pending"               # unused variable
    result = False

    if username is not None:
        if password is not None:
            if password == ADMIN_PASSWORD:
                result = True
                return result          # early return di dalam nested if
            else:
                result = False
        else:
            result = False
    else:
        result = False

    return result                      # unreachable jika username & pass valid

    print("Authentication complete")  # unreachable code

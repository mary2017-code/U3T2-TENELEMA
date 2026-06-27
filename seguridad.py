import hashlib

# ===============================
# BASE DE DATOS DE ESTUDIANTES
# ===============================

estudiantes = [
    {
        "nombre": "María Tenelema",
        "cedula": "0601234567",
        "correo": "maria@gmail.com",
        "calificacion": 9.5
    },
    {
        "nombre": "Juan Pérez",
        "cedula": "0609876543",
        "correo": "juan@gmail.com",
        "calificacion": 8.7
    }
]

# ===============================
# 1. CIFRADO DE DATOS
# ===============================

print("===== CIFRADO DE CÉDULAS =====")

for estudiante in estudiantes:
    cedula_original = estudiante["cedula"]

    cedula_cifrada = hashlib.sha256(
        cedula_original.encode()
    ).hexdigest()

    print("Nombre:", estudiante["nombre"])
    print("Cédula original:", cedula_original)
    print("Cédula cifrada:", cedula_cifrada)
    print()

# ===============================
# 2. ANONIMIZACIÓN
# ===============================

print("===== DATOS ANONIMIZADOS =====")

datos_anonimos = []

for estudiante in estudiantes:

    datos_anonimos.append({
        "nombre": "ESTUDIANTE",
        "correo": "***@gmail.com",
        "calificacion": estudiante["calificacion"]
    })

for dato in datos_anonimos:
    print(dato)

# ===============================
# 3. AUTENTICACIÓN
# ===============================

print("\n===== CONTROL DE ACCESO =====")

USUARIO = "admin"
CLAVE = "12345"

usuario = input("Usuario: ")
clave = input("Contraseña: ")

if usuario == USUARIO and clave == CLAVE:
    print("Acceso permitido.")
else:
    print("Acceso denegado.")

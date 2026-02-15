import getpass

EMPRESAS = ["Bancolombia", "EPM", "Grupo Nutresa", "Postobón"]
MATERIALES = ["PET", "CARTON", "VIDRIO", "METAL"]


def crear_usuarios():
    usuarios = []

    print("=== Registro inicial de 5 gestores ambientales ===")
    for i in range(5):
        print(f"\nGestor #{i + 1}")
        nombre = input("Nombre: ")
        correo = input("Correo: ")
        password = getpass.getpass("Password: ")

        # Selección de empresa válida
        print("Seleccione empresa:")
        for idx, emp in enumerate(EMPRESAS, start=1):
            print(f"  {idx}. {emp}")
        while True:
            try:
                opcion = int(input("Opción (1-4): "))
                if 1 <= opcion <= len(EMPRESAS):
                    empresa = EMPRESAS[opcion - 1]
                    break
                else:
                    print("Opción inválida. Intente de nuevo.")
            except ValueError:
                print("Ingrese un número válido.")

        rol = input("Rol (por ejemplo, Gestor Ambiental, Coordinador, etc.): ")

        usuario = {
            "nombre": nombre,
            "correo": correo,
            "password": password,
            "empresa": empresa,
            "rol": rol,
        }
        usuarios.append(usuario)

    return usuarios


def login(usuarios):
    print("\n=== Inicio de sesión ===")
    intentos = 0
    while intentos < 3:
        correo = input("Correo: ")
        password = getpass.getpass("Password: ")

        for u in usuarios:
            if u["correo"] == correo and u["password"] == password:
                print(f"\nBienvenido/a, {u['nombre']} de {u['empresa']} ({u['rol']})")
                return u

        intentos += 1
        print(f"Credenciales inválidas. Intento {intentos} de 3.\n")

    print("Se superó el número máximo de intentos. Saliendo del sistema.")
    return None


def registrar_recolecciones():
    print("\n=== Registro de recolecciones del día (en kg) ===")
    recolecciones = {m: [] for m in MATERIALES}

    for material in MATERIALES:
        print(f"\nMaterial: {material}")
        for i in range(1, 21):
            while True:
                try:
                    valor = float(input(f"  Medición #{i} (kg): "))
                    if valor < 0:
                        print("  La medición no puede ser negativa.")
                    else:
                        recolecciones[material].append(valor)
                        break
                except ValueError:
                    print("  Ingrese un valor numérico válido.")

    return recolecciones


def promedio(lista):
    if not lista:
        return 0.0
    return sum(lista) / len(lista)


def clasificacion_material(prom):
    if prom < 8:
        return "Bajo (hay que mejorar cultura/flujo)"
    elif 8 <= prom <= 15:
        return "Estable"
    else:
        return "Alto (excelente… o están reciclando hasta la paciencia)"


def clasificacion_global(prom):
    if prom < 10:
        return "Alerta"
    elif 10 <= prom < 15:
        return "Operación normal"
    else:
        return "Jornada sobresaliente"


def generar_reporte(recolecciones):
    print("\n=== REPORTE FINAL DE LA JORNADA ===")

    promedios_materiales = {}
    total_todo = 0
    conteo_total = 0

    for material, mediciones in recolecciones.items():
        prom = promedio(mediciones)
        promedios_materiales[material] = prom
        total_todo += sum(mediciones)
        conteo_total += len(mediciones)

        clasif = clasificacion_material(prom)
        print(f"\nMaterial: {material}")
        print(f"  Número de mediciones: {len(mediciones)}")
        print(f"  Promedio: {prom:.2f} kg")
        print(f"  Clasificación: {clasif}")

    if conteo_total > 0:
        promedio_global = total_todo / conteo_total
    else:
        promedio_global = 0.0

    clasif_global = clasificacion_global(promedio_global)

    print("\n--- Resumen global ---")
    print(f"Total de mediciones: {conteo_total}")
    print(f"Promedio global: {promedio_global:.2f} kg")
    print(f"Clasificación global: {clasif_global}")


def main():
    print("==========================================")
    print("  Sistema Medellín Recicla - Control Día")
    print("==========================================")

    usuarios = crear_usuarios()
    usuario_logueado = login(usuarios)
    if not usuario_logueado:
        return

    recolecciones = registrar_recolecciones()
    generar_reporte(recolecciones)


if __name__ == "__main__":
    main()

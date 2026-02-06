equipos_activos = []

with open("equipos.txt", "r") as archivo:
    for linea in archivo:
        codigo, nombre, estado = linea.strip().split(",")

        if estado == "activo":
            equipos_activos.append({
                "codigo": codigo,
                "nombre": nombre
            })

for equipo in equipos_activos:
    print(f"{equipo['codigo']} - {equipo['nombre']}")

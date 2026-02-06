def leer_equipos(ruta_archivo):
    equipos = []

    try:
        with open(ruta_archivo, "r") as archivo:
            for linea in archivo:
                linea = linea.strip()

                if not linea:
                    continue

                codigo, nombre, estado = linea.split(",")

                equipos.append({
                    "codigo": codigo,
                    "nombre": nombre,
                    "estado": estado
                })

    except FileNotFoundError:
        print("Error: el archivo no existe")

    return equipos


def filtrar_activos(equipos):
    activos = []

    for equipo in equipos:
        if equipo["estado"] == "activo":
            activos.append(equipo)

    return activos


def mostrar_equipos(equipos):
    for equipo in equipos:
        print(f"{equipo['codigo']} - {equipo['nombre']}")


def main():
    ruta = "equipos.txt"

    equipos = leer_equipos(ruta)
    equipos_activos = filtrar_activos(equipos)

    print("Equipos activos:")
    mostrar_equipos(equipos_activos)
    print(f"\nTotal activos: {len(equipos_activos)}")


if __name__ == "__main__":
    main()

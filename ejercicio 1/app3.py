import json


def leer_equipos(ruta):
    equipos = []

    with open(ruta, "r") as archivo:
        for linea in archivo:
            linea = linea.strip()

            if not linea:
                continue

            codigo, nombre, estado = linea.split(",")

            equipos.append({
                "codigo": codigo,
                "nombre": nombre,
                "estado": estado.lower()
            })

    return equipos


def filtrar_activos(equipos):
    return [e for e in equipos if e["estado"] == "activo"]


def guardar_json(equipos, ruta_salida):
    with open(ruta_salida, "w") as archivo:
        json.dump(equipos, archivo, indent=4)


def main():
    equipos = leer_equipos("equipos.txt")
    activos = filtrar_activos(equipos)
    guardar_json(activos, "equipos_activos.json")

    print(f"Equipos activos guardados: {len(activos)}")


if __name__ == "__main__":
    main()

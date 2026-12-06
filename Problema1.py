# Nombre del estudiante: Anyela Daniela Rey Pimentel
# Grupo: 213022_771
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def main():
    # Cada fila contiene el ID, la duración en segundos y los clics.
    sesiones = [
        [101, 181, 9],
        [102, 59, 9],
        [103, 200, 2],
        [104, 60, 3],
        [105, 180, 9],
        [106, 181, 8],
    ]

    print("Informe de compromiso por sesión")
    for id_cliente, duracion, clics in sesiones:
        nivel = clasificar_compromiso(duracion, clics)
        print(f"Cliente {id_cliente}: {nivel}")


if __name__ == "__main__":
    main()
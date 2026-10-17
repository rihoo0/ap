def solve(input_list):
    # Coordenadas iniciales
    x, y = 0, 0

    # Dirección inicial (Norte)
    direction = "norte"

    # Definir las transiciones de dirección según giro (R o L)
    transitions = {
        "norte": {"R": "este", "L": "oeste"},
        "este": {"R": "sur", "L": "norte"},
        "sur": {"R": "oeste", "L": "este"},
        "oeste": {"R": "norte", "L": "sur"}
    }

    # Movimientos en el tablero (cambio de coordenadas según dirección)
    moves = {
        "norte": (0, 1),
        "este": (1, 0),
        "sur": (0, -1),
        "oeste": (-1, 0)
    }

    # Procesar cada instrucción
    for move in input_list:
        turn = move[0]  # R o L
        steps = int(move[1:])  # Número de pasos

        # Cambiar la dirección según la instrucción
        direction = transitions[direction][turn]

        # Moverse en la dirección actual
        dx, dy = moves[direction]
        x += dx * steps
        y += dy * steps

    # Calcular la distancia
    return abs(x) + abs(y)

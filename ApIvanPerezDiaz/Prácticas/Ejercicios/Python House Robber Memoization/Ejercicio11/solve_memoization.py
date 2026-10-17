# Recurrencia del problema del ladrón
# -----------------------------------
#    t(n) = max (t(n-2) + v[n], t(n-1))
#    t(n) = 0		               : si n<0

def solve_memoization(items):
    mem = {}
    taken = []

    def t(n):
        # Primera fase: Calculamos la recurrencia guardando en
        # el diccionario la solución optima de cada subproblema.
        # ...

        # Si no hay casas devolver 0
        if n < 0:
            return 0

        # Si mem ya está completo devolver mem[n]
        if n in mem:
            return mem[n]

        # No se elige la casa actual
        skip_current = t(n - 1)

        # Se elige la casa actual
        take_current = t(n - 2) + items[n]

        mem[n] = max(take_current, skip_current)
        return mem[n]


    def fill_taken():
        # Segunda fase: Rellenamos la lista 'taken' con el
        # indice de las casas elegidas por el ladrón para
        # obtener el máximo beneficio. En el ejemplo de las
        # transparencias el contenido de esta lista es: [2,5]
        # (la segunda casa y la quinta casa).
        # ...
        n = len(items) - 1

        while n >= 0:
            # Caso para el primer Item
            if n == 0:
                taken.append(n + 1)
                n -= 1

            else:
                # Beneficio si tomamos casa actual
                take_current = items[n]
                if (n - 2) >= 0:
                    take_current += mem[n - 2]

                # Mirar si tomar el actual da mejor beneficio
                if mem[n] == take_current:
                    # Se mira si el actual es potecial necesario para el valor
                    taken.append(n + 1)
                    n -= 2      # Saltamos dos casas por ser consecutivas
                else:
                    n -= 1      # Pasamos a la siguiente casa

    n = len(items) - 1

    max_benefit = t(n)
    fill_taken()

    return max_benefit, taken[::-1]
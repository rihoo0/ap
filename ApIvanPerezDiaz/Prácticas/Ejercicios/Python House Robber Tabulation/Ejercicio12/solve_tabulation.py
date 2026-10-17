# Recurrencia del problema del ladrón
# -----------------------------------
#    t(n) = max (t(n-2) + v[n], t(n-1))
#    t(n) = 0		               : si n<0

def solve_tabulation(items):
    table = []
    taken = []

    def fill_table():
        # Primera fase: Rellenamos la lista 'table' con las
        # soluciones de todos los subproblemas (o sea, los
        # beneficios que puede conseguir el ladrón).

        n = len(items)

        if n <= 0:
            table.append(0)
            return 0

        elif n == 1:
            table.append(0)     # beneficio de robar 0 casas
            table.append(items[0])      # beneficio de robar solo 1 casa
            return items[0]

        table.append(0)
        table.append(items[0])

        for i in range(1, n):
            skip_house = table[i]   # Me quedo con el valor de la tabla

            take_house = items[i]   # Me quedo con el valor nuevo
            if (i - 2) >= 0:
                take_house += table[i - 1] # La actual más dos valores atrás

            table.append(max(take_house, skip_house))

        mejor = table[-1]   # Último dígito de la tabla
        return mejor

    def fill_taken():
        # Segunda fase: Rellenamos la lista 'taken' con el
        # indice de las casas elegidas por el ladrón para
        # obtener el máximo beneficio. En el ejemplo de las
        # transparencias el contenido de esta lista es: [2,5]
        # (la segunda casa y la quinta casa).

        n = len(items) - 1  # Indice última casa
        valor = table[-1]

        if valor <= 0:
            return

        while n >= 0:
            # Caso para la primera casa
            if n == 0:
                taken.append(n + 1)
                n -= 1

            # Caso para el resto de casas
            else:
                # Beneficio de robar la casa
                take_current = items[n]
                if n - 2 >= 0:
                    take_current += table[n - 1]

                # Mirar si es la óptima (comprueba si la suma del item más el anterior pertenece a la tabla)
                if take_current == table[n + 1]:
                    taken.append(n + 1)
                    n -= 2
                else:
                    n -= 1


    value = fill_table()
    fill_taken()
    return value, taken[::-1], table
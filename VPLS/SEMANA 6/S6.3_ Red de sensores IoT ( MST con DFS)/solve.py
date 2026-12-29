from  simple_stack import Stack

def kruskal_mst_dfs(G):
    """
    Calcula MST con Kruskal detectando ciclos mediante DFS en grafo parcial.

    Parámetros
    ----------
    G : minigraph.MiniGraph
        Grafo no dirigido ponderado que devuelve:
        - `G.nodes()` lista de pares (nodeid, data).
        - `G.edges()` tuplas (u, v, label, data, directed), con `label` = longitud en metros.

    Retorna
    -------
    tuple | None
        (mst_edges, mst_length, total_length) si grafo es conexo y existe MST.
        None si el grafo no es conexo.

    Detalles de implementación
    --------------------------
    - Orden determinista: ordenar aristas por (w, a, b), con `a <= b`.
    - Detección de ciclo: antes de añadir arista (u, v, w),
      realizar DFS sobre grafo PARCIAL y si ya hay camino u->v,
      descartar arista para evitar ciclo.
    - Al añadir al MST, registrar (a, b, w) con `a <= b` y w en metros.
    - Devolver también `mst_length` (longitud total del cable del MST)
      y `total_length` (suma de las longitudes de todas las conexiones del grafo),
      ambas en metros.

    Nota
    ----
    - La lectura de entrada y la generación de la salida exacta
      las gestiona `main.py`.
    """

    nodos = [nid for nid, _ in G.nodes()]
    aristas = []
    total_length = 0
    for u, v, w, _, _ in G.edges():
        a, b = (u, v) if u <= v else (v, u)
        aristas.append((w, a, b))
        total_length += w
    aristas.sort()

    adj = {n: [] for n in nodos}
    mst = []
    mst_length = 0

    for w, a, b in aristas:
        # DFS sobre el grafo parcial: ¿ya hay camino a -> b?
        ciclo = (a == b)
        visitados = {a}
        pila = Stack()
        pila.push(a)
        while not ciclo and not pila.isEmpty():
            actual = pila.pop()
            for vecino in adj[actual]:
                if vecino == b:
                    ciclo = True
                    break
                if vecino not in visitados:
                    visitados.add(vecino)
                    pila.push(vecino)
        if ciclo:
            continue

        adj[a].append(b)
        adj[b].append(a)
        mst.append((a, b, w))
        mst_length += w

    if len(mst) != len(nodos) - 1:
        return None
    return mst, mst_length, total_length

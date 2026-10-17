int: n = 5;  % casillas de 1 a 5, 6 es abandono

set of int: Dado = 1..6;

set of int: Casillas = 1..6;

array[1..n] of var Dado: tirada;

array[1..n+1] of var Casillas: posicion;

constraint posicion[1] = 1;

constraint forall(i in 1..n)(
    if posicion[i] = 1 then
        (tirada[i] = 3 -> posicion[i+1] = 2) /\
        (tirada[i] = 5 -> posicion[i+1] = 3) /\
        (tirada[i] in {1, 2, 4, 6} -> posicion[i+1] = 1)
    elseif posicion[i] = 2 then
        (tirada[i] in {3, 4, 5, 6} -> posicion[i+1] = 3) /\
        (tirada[i] in {1, 2} -> posicion[i+1] = if i >= 3 /\ tirada[i-1] in {1, 2} /\ tirada[i-2] in {1, 2} then 1 else 2 endif)
    elseif posicion[i] = 3 then
        (tirada[i] = 6 -> posicion[i+1] = 4) /\
        (tirada[i] = 2 -> posicion[i+1] = 2) /\
        (tirada[i] in {1, 3, 4, 5} -> posicion[i+1] = posicion[i])
    elseif posicion[i] = 4 then
        (tirada[i] in {4, 5, 6} -> posicion[i+1] = 5) /\
        (tirada[i] in {1, 2, 3} -> posicion[i+1] = 6)
    else
        posicion[i+1] = posicion[i]
    endif);

constraint posicion[n] = 5;

solve satisfy;

output["Tirada: ", show(tirada), "\n", "Pathing: ", show(posicion), "\n"];



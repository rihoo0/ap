include "globals.mzn";

% Número de parcelas
int: N;

% Rango de las dosis permitidas
int: min_dosis = 1;
int: max_dosis = 30;

% Salida
output ["Dosis para cada parcela: \(dosis) suma =\(sum(dosis))"];

% ---------------------- Resuelve el ejercicio a partir de aqui

%RESTRICCIÓN CADA PARCELA RECIBE DOSIS DISTINTAS
array [1..N] of var min_dosis..max_dosis: dosis;
constraint all_different(dosis);

%RESTRICCIÓN PROMEDIO
constraint forall(i in 1..N - 2)(
    dosis[i + 1] != (dosis[i] + dosis[i + 2]) div 2
);

%RESTRICCIÓN POR GRUPOS
constraint forall(i in 1..(N div 2), j in ((N div 2) + 1)..N)(
    dosis[i] < dosis[j]
);

solve minimize sum(dosis);
% SEQUENCE

int : n = 5;    %Parametro para definir tamaño del array 
array [1..n] of var 0..3: sequence;    %Array segun condiciones
constraint sequence[1] = 0;    %first value = 0
constraint sequence[n] = 3;    %last value = 3
constraint forall(i in 1..n - 1) (
    sequence[i] + sequence[i + 1] <= 3 
);

constraint forall(i in 1..n) (
    i mod 3 = 0 -> sequence[i] >= 2
);
 
solve maximize sum(sequence);

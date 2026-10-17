int: n= 5;

%Introduzca el código a partir de esta línea

array [1..n] of var 0..3: sequence;

constraint sequence[1] = 0;
constraint sequence[n] = 3;
constraint forall(i in 1..n - 1)(
    (sequence[i] + sequence[i + 1] <= 3)
);
constraint forall(i in 1..n where i mod 3 = 0)(
    sequence[i] >= 2
);

solve maximize sum(sequence);

output["x = ", show(sequence)];


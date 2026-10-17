% Use this editor as a MiniZinc scratch book
%Rosa es maestra y quiere repartir caramelos a un grupo de  niños que están sentados en fila. Cada niño tiene una nota asociada (un número entero), y la posición de cada niño en la fila está dada por el índice en el array de notas.
%Rosa quiere repartir los caramelos siguiendo estas reglas:
%Mínimo un caramelo por niño: cada niño debe recibir al menos un caramelo.

%Relación con los vecinos según la nota:

%Si un niño tiene la misma nota que su vecino a la derecha, ambos deben recibir la misma cantidad de caramelos.

%Si un niño tiene nota menor que su vecino, debe recibir menos caramelos que el vecino.

%Si un niño tiene nota mayor que su vecino, debe recibir más caramelos que el vecino.

%Equidad global: ningún niño puede tener más del doble de caramelos que cualquier otro niño en la fila.

%El objetivo de Rosa es minimizar el número total de caramelos repartidos cumpliendo todas estas reglas.
int: n;
array[1..n] of int: nota;        % Puntuación de cada niño; el indice del array
                                 % indica la posición donde está sentado.

int: max_caramelos = 100000;

%Escribe a parti de aqui
array[1..n] of var 1..max_caramelos: caramelos_nino;
var int: caramelos_dados;

constraint forall(i in 1..n-1 where nota[i]== nota[i+1])(caramelos_nino[i] = caramelos_nino[i+1]);
constraint forall(i in 1..n-1 where nota[i] < nota[i+1])(caramelos_nino[i] < caramelos_nino[i+1]);
constraint forall(i in 1..n-1 where nota[i] > nota[i+1])(caramelos_nino[i] > caramelos_nino[i+1]);
constraint forall(i, j in 1..n where i != j)(caramelos_nino[i] <= 2*caramelos_nino[j]);
caramelos_dados = sum(i in 1..n)(caramelos_nino[i]);

solve minimize caramelos_dados;
output ["Caramelos de cada niño = \(caramelos_nino)\n Total de caramelos dados = \(caramelos_dados)"];
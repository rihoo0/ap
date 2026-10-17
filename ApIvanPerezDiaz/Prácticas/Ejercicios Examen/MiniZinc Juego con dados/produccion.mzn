int: n = 5;  % Numero de tiradas del dado

set of int: Casillas = 1..5;  % Numero de casillas

set of int: Numeros = 1..6;   % Numeros del dado

array[1..n] of var Numeros: tiradas;  % Tiradas del dado

array[1..n] of var Casillas: posicion;  % Posición en el tablero

% Poner el código a partir de aquí
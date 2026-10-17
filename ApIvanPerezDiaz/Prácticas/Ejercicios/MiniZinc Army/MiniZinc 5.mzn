%Escribir aquí la solución
var int: maximo = 10000;

var 0..1000: F;
var 0..400: L;
var 0..500: Z;
var 0..150: J;

var int: fuerza = F*6 + L*10 + Z*8 + J*40;
var int: coste = F*13 + L*21 + Z*17 + J*100;
constraint coste <= maximo;

solve maximize fuerza;
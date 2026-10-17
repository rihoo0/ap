%Escribir aquí la solución


var 0..10000: presupuesto;
var int: fuerza;


var 0..1000: FP;
var 0..400: LP;
var 0..500: ZP;
var 0..150: JP;

int: FF = 6;
int: LF = 10;
int: ZF = 8;
int: JF = 40;

constraint presupuesto= (FP*13) + (LP*21) + (ZP*17) + (JP*100);
constraint fuerza = (FP*FF) + (LF*LP) + (ZF*ZP) + (JF*JP);

solve maximize fuerza;

output["F = ", show(FP), "\nL = ", show(LP), "\nZ = ", show(ZP), "\nJ = ", show(JP)];
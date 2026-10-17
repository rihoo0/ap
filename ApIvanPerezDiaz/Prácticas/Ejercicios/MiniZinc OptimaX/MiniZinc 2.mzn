% Use this editor as a MiniZinc scratch book
var 0..10: x;

constraint (x mod 4) = 0;

var int: obj = (x - 7)^2;

solve minimize obj;

output["x = ", show(x), " obj = ", show(obj), "\n"]; 
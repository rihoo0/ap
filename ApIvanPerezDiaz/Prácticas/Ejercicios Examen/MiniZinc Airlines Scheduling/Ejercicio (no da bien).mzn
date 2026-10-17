include "globals.mzn";

% Conjunto de vuelos y franjas horarias disponibles
set of int: Flights = 1..5;
set of int: TimeSlots = 1..10;

% Parámetros: Tiempo de inicio y finalización de cada vuelo, capacidad de las franjas horarias
array[Flights] of int: start_time = [1, 2, 3, 4, 5];
array[Flights] of int: end_time = [6, 7, 8, 9, 10]; 
array[TimeSlots] of int: slot_capacity = [2, 3, 2, 3, 2, 3, 2, 2, 2, 2];

% Variables de decisión: Indicar si el vuelo f se ejecuta en el timeslot t
array[Flights, TimeSlots] of var bool: assigned;

% Output
output [
  "Slots asignados:\n",
  show(assigned)
];

% ---------- Introducir el código a partir de aquí ----------

% Restricción 1: Cada vuelo debe ocupar todas las franjas entre su hora de inicio y fin
constraint forall(f in Flights, t in TimeSlots)(
  assigned[f, t] = (t >= start_time[f] /\ t <= end_time[f])
);

% Restricción 2: No se puede superar la capacidad de cada franja horaria
constraint forall(t in TimeSlots)(
  sum(f in Flights)(assigned[f, t]) <= slot_capacity[t]
);

solve satisfy;



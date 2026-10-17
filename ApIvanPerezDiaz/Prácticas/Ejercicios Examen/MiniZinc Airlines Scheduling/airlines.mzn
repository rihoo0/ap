include "globals.mzn";

% Conjunto de vuelos y franjas horarias disponibles
set of int: Flights;
set of int: TimeSlots;

% Parámetros: Tiempo de inicio y finalización de cada vuelo, capacidad de las franjas horarias
array[Flights] of var TimeSlots: start_time;
array[Flights] of var TimeSlots: end_time;
array[TimeSlots] of int: slot_capacity;

% Variables de decisión: Asignación de franjas horarias a vuelos
array[Flights] of var TimeSlots: assigned_time_slot;

output ["Slots asignados: ", show(assigned_time_slot)];

% ---------- Introducir el código a partir de aquí ---------- 

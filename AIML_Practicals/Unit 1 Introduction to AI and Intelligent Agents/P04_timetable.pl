% Practical 4: College Timetable Knowledge Base
% class_slot(Day, Time, Subject, Faculty, Room)
class_slot(monday,    '9-10',  ai,   sharma, r101).
class_slot(monday,    '10-11', dbms, verma,  r102).
class_slot(tuesday,   '9-10',  os,   gupta,  r101).
class_slot(tuesday,   '11-12', ai,   sharma, lab1).
class_slot(wednesday, '10-11', dbms, verma,  lab2).
class_slot(thursday,  '9-10',  os,   gupta,  r103).
class_slot(friday,    '2-3',   ai,   sharma, r101).

faculty_teaches(F, S)     :- class_slot(_, _, S, F, _).
subject_room(S, R)        :- class_slot(_, _, S, _, R).
faculty_schedule(F, D, T) :- class_slot(D, T, _, F, _).
room_busy(R, D, T)        :- class_slot(D, T, _, _, R).
free_at(R, D, T)          :- \+ room_busy(R, D, T).

main :-
    write('Q1: Subjects taught by sharma:'), nl,
    setof(S, faculty_teaches(sharma, S), L1), format("  ~w~n", [L1]),
    write('Q2: Classrooms used for dbms:'), nl,
    setof(R, subject_room(dbms, R), L2), format("  ~w~n", [L2]),
    write('Q3: Who teaches on monday?'), nl,
    forall(class_slot(monday, T, S, F, R), format("  ~w: ~w by ~w in ~w~n", [T,S,F,R])),
    write('Q4: Schedule of gupta:'), nl,
    forall(faculty_schedule(gupta, D, T), format("  ~w at ~w~n", [D,T])),
    write('Q5: Is r101 free on monday 10-11?  '),
    ( free_at(r101, monday, '10-11') -> write(yes) ; write(no) ), nl,
    write('Q6: Is r101 free on monday 9-10?   '),
    ( free_at(r101, monday, '9-10') -> write(yes) ; write(no) ), nl.

% Practical 12: N-Queens using backtracking
% A solution is a list of rows; position i in the list = column i.
queens(N, Qs) :- numlist(1, N, Rows), place(Rows, [], Qs).

place([], Qs, Qs).
place(Unplaced, Safe, Qs) :-
    select(Q, Unplaced, Rest),
    no_attack(Q, Safe, 1),
    place(Rest, [Q|Safe], Qs).

no_attack(_, [], _).
no_attack(Q, [Q1|Qs], D) :-
    Q =\= Q1 + D, Q =\= Q1 - D,          % diagonal check (rows are distinct by select/3)
    D1 is D+1, no_attack(Q, Qs, D1).

show(Qs) :-
    length(Qs, N),
    forall(member(Q, Qs),
           ( forall(between(1, N, C), ( C =:= Q -> write('Q ') ; write('. ') )), nl )).

main :-
    queens(4, S4), format("4-Queens solution (row numbers per column): ~w~n", [S4]), show(S4),
    nl, queens(8, S8), format("8-Queens solution: ~w~n", [S8]), show(S8),
    aggregate_all(count, queens(4,_), C4), aggregate_all(count, queens(6,_), C6), aggregate_all(count, queens(8,_), C8),
    format("~nNumber of solutions: N=4 -> ~w, N=6 -> ~w, N=8 -> ~w~n", [C4, C6, C8]).

% Practical 9: Hill Climbing - maximise f(x) = -(x-6)^2 + 36 over integers 0..12
f(X, Y) :- Y is -(X-6)*(X-6) + 36.
neighbour(X, N) :- N is X-1, N >= 0.
neighbour(X, N) :- N is X+1, N =< 12.

best_neighbour(X, BestN, BestV) :-
    findall(V-N, (neighbour(X, N), f(N, V)), L),
    msort(L, Sorted), last(Sorted, BestV-BestN).

climb(X, Final) :-
    f(X, V), format("x = ~w, f(x) = ~w~n", [X, V]),
    best_neighbour(X, N, NV),
    ( NV > V -> climb(N, Final) ; Final = X ).

main :-
    write('Start x = 1'), nl, climb(1, R1), f(R1, V1),
    format("Hill climbing stopped at x = ~w with f(x) = ~w~n~n", [R1, V1]),
    write('Start x = 11'), nl, climb(11, R2), f(R2, V2),
    format("Hill climbing stopped at x = ~w with f(x) = ~w~n", [R2, V2]).

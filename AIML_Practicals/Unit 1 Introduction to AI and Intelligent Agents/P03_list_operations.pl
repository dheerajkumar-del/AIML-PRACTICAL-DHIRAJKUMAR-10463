% Practical 3: append, reverse, member search and length of a list

my_append([], L, L).
my_append([H|T], L, [H|R]) :- my_append(T, L, R).

my_reverse(L, R) :- rev(L, [], R).
rev([], Acc, Acc).
rev([H|T], Acc, R) :- rev(T, [H|Acc], R).

my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).

my_length([], 0).
my_length([_|T], N) :- my_length(T, N1), N is N1 + 1.

main :-
    my_append([1,2,3], [4,5], L1),
    format("append([1,2,3],[4,5]) = ~w~n", [L1]),
    my_reverse([a,b,c,d], L2),
    format("reverse([a,b,c,d]) = ~w~n", [L2]),
    ( my_member(c, [a,b,c,d]) -> R1 = found ; R1 = 'not found' ),
    format("member(c,[a,b,c,d]) -> ~w~n", [R1]),
    ( my_member(z, [a,b,c,d]) -> R2 = found ; R2 = 'not found' ),
    format("member(z,[a,b,c,d]) -> ~w~n", [R2]),
    my_length([10,20,30,40,50], N),
    format("length([10,20,30,40,50]) = ~w~n", [N]),
    findall(X-Y, my_append(X, Y, [1,2]), Splits),
    format("All ways to split [1,2]: ~w~n", [Splits]).

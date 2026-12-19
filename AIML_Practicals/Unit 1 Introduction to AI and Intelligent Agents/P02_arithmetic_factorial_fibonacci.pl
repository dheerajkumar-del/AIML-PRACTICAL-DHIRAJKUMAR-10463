% Practical 2: Arithmetic operations, Factorial and Fibonacci using recursion

arith(A, B) :-
    Sum  is A + B,   Diff is A - B,   Prod is A * B,
    Quot is A / B,   IDiv is A // B,  Mod  is A mod B,  Pow is A ** B,
    format("~w + ~w = ~w~n", [A,B,Sum]),
    format("~w - ~w = ~w~n", [A,B,Diff]),
    format("~w * ~w = ~w~n", [A,B,Prod]),
    format("~w / ~w = ~w~n", [A,B,Quot]),
    format("~w // ~w = ~w~n", [A,B,IDiv]),
    format("~w mod ~w = ~w~n", [A,B,Mod]),
    format("~w ** ~w = ~w~n", [A,B,Pow]).

% Factorial: fact(N, F)
fact(0, 1) :- !.
fact(N, F) :- N > 0, N1 is N-1, fact(N1, F1), F is N * F1.

% Fibonacci: fib(N, F)
fib(0, 0) :- !.
fib(1, 1) :- !.
fib(N, F) :- N > 1, N1 is N-1, N2 is N-2, fib(N1, F1), fib(N2, F2), F is F1+F2.

% Print first N Fibonacci numbers
fib_series(N) :- N1 is N-1, forall(between(0, N1, I), (fib(I, F), write(F), write(' '))), nl.

main :-
    write('--- Arithmetic (10, 3) ---'), nl, arith(10, 3),
    write('--- Factorial ---'), nl,
    forall(member(N, [0,1,5,7,10]), (fact(N, F), format("~w! = ~w~n", [N,F]))),
    write('--- First 10 Fibonacci numbers ---'), nl, fib_series(10).

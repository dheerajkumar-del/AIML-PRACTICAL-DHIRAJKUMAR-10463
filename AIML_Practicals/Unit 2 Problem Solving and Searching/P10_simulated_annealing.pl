% Practical 10: Simulated Annealing vs Hill Climbing
% f has a local maximum at x=3 (value 10) and global maximum at x=14 (value 30)
:- use_module(library(random)).
val(0,0). val(1,4). val(2,8). val(3,10). val(4,6). val(5,2). val(6,1). val(7,2).
val(8,4). val(9,8). val(10,12). val(11,18). val(12,24). val(13,28). val(14,30). val(15,26).

% ---- plain hill climbing ----
hc(X, F) :-
    findall(V-N, (member(D,[-1,1]), N is X+D, val(N,V)), L), msort(L,S), last(S,BV-BN),
    val(X, V0),
    ( BV > V0 -> hc(BN, F) ; F = X ).

% ---- simulated annealing ----
sa(X, T, Final) :-
    T < 0.01, !, Final = X.
sa(X, T, Final) :-
    random_member(D, [-1,1]), N is X + D,
    ( val(N, VN) ->
        val(X, VX), Delta is VN - VX,
        ( Delta > 0 -> X1 = N
        ; random(R), P is exp(Delta / T), ( R < P -> X1 = N ; X1 = X ) )
    ; X1 = X ),
    T1 is T * 0.99,
    sa(X1, T1, Final).

main :-
    set_random(seed(42)),
    hc(0, H), val(H, HV),
    format("Hill climbing from x=0  -> x=~w, f=~w  (stuck in LOCAL maximum)~n", [H, HV]),
    findall(F, ( between(1,10,_), sa(0, 50.0, F) ), Finals),
    format("Simulated annealing, 10 runs from x=0 -> final x values: ~w~n", [Finals]),
    findall(V, (member(X,Finals), val(X,V)), Vs),
    format("Corresponding f(x) values: ~w~n", [Vs]),
    aggregate_all(count, (member(X,Finals), val(X,V), V >= 28), Good),
    format("Runs that escaped local maximum (f>=28): ~w / 10~n", [Good]).

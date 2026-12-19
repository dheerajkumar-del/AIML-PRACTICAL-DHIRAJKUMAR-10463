% Practical 11: Map-Coloring as a CSP solved by backtracking
% Map of Australia: wa, nt, sa, q, nsw, v, t
color(red). color(green). color(blue).
adjacent(wa,nt). adjacent(wa,sa). adjacent(nt,sa). adjacent(nt,q).
adjacent(sa,q).  adjacent(sa,nsw). adjacent(sa,v). adjacent(q,nsw). adjacent(nsw,v).

neighbours(R, N) :- adjacent(R, N) ; adjacent(N, R).

% assign(Regions, PartialAssignment, FinalAssignment) - backtracking search
assign([], A, A).
assign([R|Rs], Acc, A) :-
    color(C),
    \+ ( neighbours(R, N), member(N-C, Acc) ),      % constraint check
    assign(Rs, [R-C|Acc], A).

main :-
    Regions = [wa, nt, sa, q, nsw, v, t],
    assign(Regions, [], Sol), reverse(Sol, S),
    write('One valid colouring:'), nl,
    forall(member(R-C, S), format("  ~w = ~w~n", [R, C])),
    aggregate_all(count, assign(Regions, [], _), N),
    format("Total number of valid colourings with 3 colours: ~w~n", [N]).

% Practical 8: A* Search, f(n) = g(n) + h(n)
edge(s,a,1). edge(s,b,4). edge(a,b,2). edge(a,c,5). edge(a,d,12).
edge(b,c,2). edge(c,d,3). edge(c,g,10). edge(d,g,2).
connected(X,Y,C) :- edge(X,Y,C) ; edge(Y,X,C).
h(s,7). h(a,6). h(b,4). h(c,4). h(d,2). h(g,0).     % admissible heuristic

% frontier items: F-G-[Node|Path]
astar(Start, Goal, Path, Cost) :-
    h(Start, H),
    astar_loop([H-0-[Start]], Goal, [], RevPath, Cost),
    reverse(RevPath, Path).

astar_loop([_-G-[Goal|Rest]|_], Goal, _, [Goal|Rest], G) :- !.
astar_loop([F-G-[Node|Rest]|Frontier], Goal, Closed, Path, Cost) :-
    ( memberchk(Node, Closed) -> astar_loop(Frontier, Goal, Closed, Path, Cost)
    ; format("Expanding ~w  g=~w  f=~w~n", [Node, G, F]),
      findall(F2-G2-[Next,Node|Rest],
              ( connected(Node, Next, C), \+ memberchk(Next, Closed),
                G2 is G + C, h(Next, H2), F2 is G2 + H2 ),
              Children),
      append(Frontier, Children, F1),
      keysort(F1, Sorted),
      astar_loop(Sorted, Goal, [Node|Closed], Path, Cost) ).

main :- astar(s, g, P, C), format("Optimal path: ~w~nTotal cost  : ~w~n", [P, C]).

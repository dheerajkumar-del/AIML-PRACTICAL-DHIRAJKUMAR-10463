% Practical 7: Greedy Best-First Search (expands the node with smallest h(n) only)
edge(s,a). edge(s,b). edge(a,c). edge(a,d). edge(b,e). edge(b,f). edge(d,g). edge(e,g). edge(f,g).
connected(X,Y) :- edge(X,Y) ; edge(Y,X).
% heuristic: estimated distance to goal g
h(s,7). h(a,5). h(b,4). h(c,6). h(d,2). h(e,3). h(f,3). h(g,0).

% frontier items are H-[Node|PathSoFar]; kept sorted by H
greedy(Start, Goal, Path) :-
    h(Start, H),
    greedy_loop([H-[Start]], Goal, [], RevPath),
    reverse(RevPath, Path).

greedy_loop([_-[Goal|Rest]|_], Goal, _, [Goal|Rest]) :- !.
greedy_loop([_-[Node|Rest]|Frontier], Goal, Closed, Path) :-
    h(Node, Hn), format("Expanding ~w (h = ~w)~n", [Node, Hn]),
    findall(Hc-[Next,Node|Rest],
            ( connected(Node, Next), \+ memberchk(Next, [Node|Closed]), \+ memberchk(Next, Rest), h(Next, Hc) ),
            Children),
    append(Frontier, Children, Frontier1),
    keysort(Frontier1, Sorted),
    greedy_loop(Sorted, Goal, [Node|Closed], Path).

main :- greedy(s, g, P), format("Path found by Greedy BFS: ~w~n", [P]).

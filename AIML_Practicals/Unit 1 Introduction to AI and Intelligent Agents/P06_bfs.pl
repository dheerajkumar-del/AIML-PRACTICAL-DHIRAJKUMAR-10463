% Practical 6: Breadth-First Search - shortest path (fewest edges) in a graph
edge(a,b). edge(a,c). edge(b,d). edge(b,e). edge(c,f). edge(e,g). edge(f,g). edge(d,h). edge(g,h).
connected(X,Y) :- edge(X,Y) ; edge(Y,X).      % undirected graph

% bfs(Start, Goal, Path)
bfs(Start, Goal, Path) :- bfs_queue([[Start]], Goal, [Start], RevPath), reverse(RevPath, Path).

bfs_queue([[Goal|Rest]|_], Goal, _, [Goal|Rest]) :- !.
bfs_queue([[Node|Rest]|Queue], Goal, Visited, Path) :-
    findall([Next,Node|Rest],
            ( connected(Node, Next), \+ member(Next, Visited) ),
            NewPaths),
    findall(N, member([N|_], NewPaths), NewNodes),
    append(Visited, NewNodes, Visited1),
    append(Queue, NewPaths, Queue1),                 % FIFO queue => breadth first
    bfs_queue(Queue1, Goal, Visited1, Path).

main :-
    forall(member(S-G, [a-h, a-g, c-d, b-f]),
           ( bfs(S, G, P), length(P, N), L is N-1,
             format("Shortest path ~w -> ~w : ~w  (edges = ~w)~n", [S,G,P,L]) )).

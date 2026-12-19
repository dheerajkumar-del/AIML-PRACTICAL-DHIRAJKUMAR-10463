% Practical 5: Student Performance Analysis using rules
% marks(Student, Percentage)
marks(amit, 91).   marks(riya, 78).   marks(karan, 35).
marks(neha, 88).   marks(rohan, 52).  marks(sita, 39).   marks(vikas, 60).

category(S, topper)  :- marks(S, M), M >= 85.
category(S, average) :- marks(S, M), M >= 40, M < 85.
category(S, fail)    :- marks(S, M), M < 40.

main :-
    forall(marks(S, M), (category(S, C), format("~w (~w%) -> ~w~n", [S, M, C]))),
    forall(member(C, [topper, average, fail]),
           ( findall(S, category(S, C), L), format("~w list: ~w~n", [C, L]) )).

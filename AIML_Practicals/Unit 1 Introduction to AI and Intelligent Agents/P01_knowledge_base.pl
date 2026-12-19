% Practical 1: Simple Knowledge Base (Student-Course Database)
% Sections: Domains/Facts (data), Predicates (relations), Clauses (rules), Goals (queries)

% ---- FACTS ----
student(amit).   student(riya).   student(karan).   student(neha).
course(ai).      course(dbms).    course(os).
enrolled(amit, ai).    enrolled(amit, dbms).
enrolled(riya, ai).    enrolled(riya, os).
enrolled(karan, dbms).
enrolled(neha, ai).    enrolled(neha, dbms).   enrolled(neha, os).
teaches(sharma, ai).   teaches(verma, dbms).   teaches(gupta, os).

% ---- CLAUSES (rules) ----
classmates(X, Y) :- enrolled(X, C), enrolled(Y, C), X \= Y.
taught_by(S, T)  :- enrolled(S, C), teaches(T, C).

% ---- GOALS (queries) ----
main :-
    write('Q1: Who is enrolled in ai?'), nl,
    forall(enrolled(S, ai), (write('  '), write(S), nl)),
    write('Q2: Courses taken by neha:'), nl,
    forall(enrolled(neha, C), (write('  '), write(C), nl)),
    write('Q3: Is karan enrolled in os?  '),
    ( enrolled(karan, os) -> write(yes) ; write(no) ), nl,
    write('Q4: Teachers of amit:'), nl,
    forall(taught_by(amit, T), (write('  '), write(T), nl)),
    write('Q5: Classmates of riya (distinct):'), nl,
    setof(Y, classmates(riya, Y), L), write('  '), write(L), nl.

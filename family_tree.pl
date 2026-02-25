% ============================================================
% Assignment 8: Building a Family Tree in Prolog
% Advanced Programming Languages (MSCS-632-A01)
%
% This program defines a family tree using Prolog facts and
% rules. It demonstrates logical inference, pattern matching,
% and recursive queries for family relationships.
% ============================================================

% --------------------------------------------------------
% FACTS: Basic family relationships
% --------------------------------------------------------

% Gender facts
male(john).
male(robert).
male(david).
male(michael).
male(james).
male(william).
male(daniel).
male(matthew).
male(andrew).

female(mary).
female(susan).
female(linda).
female(sarah).
female(emily).
female(jessica).
female(olivia).
female(emma).

% Parent relationships: parent(Parent, Child)
% Generation 1 -> Generation 2
parent(john, robert).
parent(john, susan).
parent(john, david).
parent(mary, robert).
parent(mary, susan).
parent(mary, david).

% Generation 2 -> Generation 3
parent(robert, michael).
parent(robert, sarah).
parent(linda, michael).
parent(linda, sarah).

parent(susan, james).
parent(susan, emily).
parent(william, james).
parent(william, emily).

parent(david, jessica).
parent(david, daniel).
parent(emma, jessica).
parent(emma, daniel).

% Generation 3 -> Generation 4
parent(michael, matthew).
parent(michael, olivia).
parent(emily, andrew).

% --------------------------------------------------------
% RULES: Derived relationships
% --------------------------------------------------------

% Father: X is the father of Y if X is male and X is a parent of Y
father(X, Y) :-
    male(X),
    parent(X, Y).

% Mother: X is the mother of Y if X is female and X is a parent of Y
mother(X, Y) :-
    female(X),
    parent(X, Y).

% Child: X is a child of Y if Y is a parent of X
child(X, Y) :-
    parent(Y, X).

% Son: X is a son of Y
son(X, Y) :-
    male(X),
    parent(Y, X).

% Daughter: X is a daughter of Y
daughter(X, Y) :-
    female(X),
    parent(Y, X).

% Grandparent: X is the grandparent of Y (using recursion through parent)
grandparent(X, Y) :-
    parent(X, Z),
    parent(Z, Y).

% Grandfather: X is the grandfather of Y
grandfather(X, Y) :-
    male(X),
    grandparent(X, Y).

% Grandmother: X is the grandmother of Y
grandmother(X, Y) :-
    female(X),
    grandparent(X, Y).

% Grandchild: X is a grandchild of Y
grandchild(X, Y) :-
    grandparent(Y, X).

% Sibling: X and Y are siblings if they share the same parent and are different
sibling(X, Y) :-
    parent(Z, X),
    parent(Z, Y),
    X \= Y.

% Brother: X is a brother of Y
brother(X, Y) :-
    male(X),
    sibling(X, Y).

% Sister: X is a sister of Y
sister(X, Y) :-
    female(X),
    sibling(X, Y).

% Uncle: X is an uncle of Y (X is the brother of Y's parent)
uncle(X, Y) :-
    brother(X, Z),
    parent(Z, Y).

% Aunt: X is an aunt of Y (X is the sister of Y's parent)
aunt(X, Y) :-
    sister(X, Z),
    parent(Z, Y).

% Cousin: X and Y are cousins if their parents are siblings
cousin(X, Y) :-
    parent(PX, X),
    parent(PY, Y),
    sibling(PX, PY),
    X \= Y.

% --------------------------------------------------------
% RECURSIVE RULES: Ancestor and Descendant
% --------------------------------------------------------

% Ancestor: X is an ancestor of Y (recursive)
% Base case: X is a direct parent of Y
ancestor(X, Y) :-
    parent(X, Y).
% Recursive case: X is a parent of Z, and Z is an ancestor of Y
ancestor(X, Y) :-
    parent(X, Z),
    ancestor(Z, Y).

% Descendant: X is a descendant of Y (recursive)
% Base case: X is a direct child of Y
descendant(X, Y) :-
    parent(Y, X).
% Recursive case: Z is a child of Y, and X is a descendant of Z
descendant(X, Y) :-
    parent(Y, Z),
    descendant(X, Z).

% --------------------------------------------------------
% FAMILY TREE VISUALIZATION (text-based)
% --------------------------------------------------------
%
%         John  ---  Mary
%        /     |       \
%    Robert  Susan    David
%    (Linda) (William) (Emma)
%     / \     / \      / \
%  Michael Sarah James Jessica
%   Emily        Daniel
%   / \           |
% Matthew Olivia Andrew
%
% --------------------------------------------------------

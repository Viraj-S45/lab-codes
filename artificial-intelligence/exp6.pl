% Facts
fruit(apple).
fruit(mango).
fruit(banana).

% Rules
is_fruit(X) :- fruit(X).

% Example Queries:
?- is_fruit(apple).
% Output: true.

?- fruit(X).
% Output: X = apple ; X = mango ; X = banana.
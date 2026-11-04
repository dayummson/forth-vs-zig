\ Bounded Factorial in Forth (gforth)
\ Features: Implicit data stack passing, untyped cells, RPN control flow

: FACTORIAL ( n -- result )
  DUP 0 < IF DROP 0 EXIT THEN  \ Guard: return 0 if n < 0
  1 SWAP                       \ Stack layout: ( accum n )
  BEGIN
    DUP 1 >                    \ Condition check: is n > 1?
  WHILE
    SWAP OVER * SWAP           \ Multiply accum by n, maintain stack order
    1 -                        \ Decrement n counter
  REPEAT
  DROP ;                       \ Drop loop counter, leave final result

\ Usage:
5 FACTORIAL . CR               \ Pushes 5, executes, prints 120
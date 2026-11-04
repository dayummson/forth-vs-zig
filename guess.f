\ ==============================================================================
\ Program: Guess the Number Game
\ File: guess.fs
\ Run: gforth guess.fs -e "bye"
\ ==============================================================================

\ --- State Variables ---
VARIABLE SECRET-NUMBER   \ Stores the target number
VARIABLE GUESS-COUNT     \ Tracks total attempts

\ --- Helper Words ---
: RESET-GAME ( -- )
  7 SECRET-NUMBER !      \ Hardcoded target number: 7
  0 GUESS-COUNT ! ;

: PROMPT-USER ( -- n )
  CR ." Enter your guess (0-9): " 
  KEY                    \ Read a single ASCII key from terminal
  DUP EMIT CR            \ Echo character back to terminal
  48 - ;                 \ Convert ASCII character code to integer ('0' = 48)

\ --- Main Game Loop ---
: PLAY-GAME ( -- )
  RESET-GAME
  CR ." ========================================="
  CR ."      WELCOME TO FORTH GUESSING GAME     "
  CR ." ========================================="
  
  BEGIN
    1 GUESS-COUNT +!     \ Increment attempt counter by 1
    PROMPT-USER          \ Get user input onto stack
    
    DUP SECRET-NUMBER @ = IF
      CR ." [CORRECT!] You guessed it in " 
      GUESS-COUNT @ . ." attempts!" CR
      DROP 1             \ Push boolean 1 (TRUE) to exit loop
    ELSE
      DUP SECRET-NUMBER @ < IF
        CR ." [TOO LOW] Try a higher number."
      ELSE
        CR ." [TOO HIGH] Try a lower number."
      THEN
      DROP 0             \ Push boolean 0 (FALSE) to continue loop
    THEN
  UNTIL ;                \ Loop repeats until stack top is non-zero (TRUE)

\ Entry point: Start game automatically upon loading
PLAY-GAME
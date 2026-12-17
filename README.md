# Finite Automata — String Matching

## Overview

This project presents a Python implementation of a finite
automaton for solving the string-matching problem.

The main objective is to find all occurrences of a given
pattern within a text, including overlapping occurrences,
using a state-transition table.

## Theoretical Background

A Finite Automaton is a mathematical model of computation
that consists of a finite number of states and transitions
between them.

A deterministic finite automaton is defined as:

M = (Q, Σ, δ, q₀, F)

Where:

- **Q** — finite set of states.
- **Σ** — input alphabet.
- **δ** — transition function.
- **q₀** — initial state.
- **F** — set of accepting states.

For string matching, each state represents the length of
the longest prefix of the pattern that matches a suffix
of the processed text.

If the pattern has length m, the automaton contains
m + 1 states, numbered from 0 to m.

State 0 is the initial state, while state m is the
accepting state.

## Algorithm Steps

1. Determine the alphabet from the given pattern.
2. Construct the state-transition table.
3. Start processing the text from state 0.
4. Read one character at a time.
5. Determine the next state using the transition table.
6. Record a match whenever the accepting state is reached.
7. Continue searching until the entire text is processed.

## Implementation Details

The implementation consists of two main functions:

### `make_table(pattern)`

Constructs the transition table for the given pattern.

For each state and character, it determines the longest
prefix of the pattern that is also a suffix of the
newly constructed string.

### `search(text, pattern)`

Processes the input text using the transition table
and returns the starting positions of all matches.

## Main Variables

| Variable | Description |
|---|---|
| `text` | Input text |
| `pattern` | Pattern to search for |
| `alphabet` | Set of distinct pattern characters |
| `state` | Current automaton state |
| `table` | State-transition table |
| `harf` | Current character |
| `k` | Candidate prefix length |
| `result` | Positions of detected matches |

## Example

**Input:**

    text = "ababa"
    pattern = "aba"

### State-Transition Table

| State | a | b |
|---|---:|---:|
| 0 | 1 | 0 |
| 1 | 1 | 2 |
| 2 | 3 | 0 |
| 3 | 1 | 2 |

The sequence of states is:

0 → 1 → 2 → 3 → 2 → 3

The accepting state is reached twice.

**Output:**

    [0, 2]

The pattern occurs at indices 0 and 2.

## Complexity Analysis

Let:

- **n** — length of the text.
- **m** — length of the pattern.
- **a** — size of the pattern alphabet.
- **r** — number of matches.

| Operation | Complexity |
|---|---|
| Transition table construction | O(a × m³), worst-case upper bound |
| Text searching | O(n), expected |
| Transition table memory | O(a × m) |
| Result memory | O(r) |

The searching phase processes each character only once.

## Advantages

- Efficient searching after preprocessing.
- Supports overlapping pattern occurrences.
- Deterministic state transitions.
- No need to restart the search after a mismatch.

## Limitations

- Requires a preprocessing phase.
- Transition tables consume additional memory.
- This implementation rebuilds the table for each search.

## Applications

- Text processing
- String matching
- Lexical analysis
- Pattern recognition
- Compiler design
- Input validation

## Technologies

- Python 3
- Dictionaries
- Lists
- Sets
- String operations

No external libraries are required.

## How to Run

Run the following command:

    python Finite_Automata.py

## Conclusion

Finite automata provide a structured approach to
string matching by representing partial matches as states.

The implementation demonstrates how preprocessing and
state transitions can eliminate unnecessary repeated
comparisons during text searching.

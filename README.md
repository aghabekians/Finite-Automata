Finite Automata - String Matching
Python implementation | Finite automata
Overview
Search for every occurrence of a pattern inside a text, including overlapping matches.
Theoretical background
A finite automaton has a finite set of states, an alphabet, a transition function, an initial state and accepting states. Here, state q represents the length of the longest prefix of the pattern that is also a suffix of the text processed so far. For a pattern of length m, states range from 0 to m, with m as the accepting state.
Algorithm steps
1. Build the alphabet from the pattern.
2. For every state and character, append the character to the corresponding pattern prefix.
3. Find the longest suffix that is also a prefix of the pattern and store its length in the transition table.
4. Start in state 0 and process the text one character at a time.
5. When state m is reached, record the starting index i − m + 1. Continue scanning to detect overlapping matches.
Implementation details
Name	Meaning
pattern	Substring to find
harf	Character being considered
state	Current matched prefix length
table	List of transition dictionaries
k	Candidate prefix length
result	Zero-based match positions
Source: [01_finite_automata.py](01_finite_automata.py). The script includes a runnable example under if __name__ == '__main__':.
Worked example
Text: ababa; pattern: aba.
State	a	b
0	1	0
1	1	2
2	3	0
3	1	2
The state sequence is 0 → 1 → 2 → 3 → 2 → 3. State 3 is reached at indices 2 and 4, so the matches start at 0 and 2.
Expected output
[0, 2]
Why the algorithm works
The state invariant ensures that a complete match is reported exactly when the processed text ends with the pattern. Keeping the state after a match allows overlapping matches.
Complexity analysis
Scanning takes O(n) expected time using dictionary lookups. The straightforward table builder tries up to O(m) prefix lengths per state and symbol, with up to O(m) character work per trial, so its conservative worst-case bound is O(a·m³). The table uses O(a·m) space, plus O(m) temporary string space and O(r) output space. Here n is text length, m is pattern length, a is the number of distinct pattern characters, and r is the number of matches.
Applications and limitations
Useful for repeated pattern searches, text processing and lexical analysis. This implementation rebuilds the table on each call; caching it would be useful for repeated searches. Characters outside the pattern reset the state to 0. An empty pattern matches all n+1 boundaries.

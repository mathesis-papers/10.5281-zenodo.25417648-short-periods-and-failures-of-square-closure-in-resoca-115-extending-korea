Short periods and failures of square closure in RESOCA 115. Extending Korea Superintelligence Labs’ answers to Formenti and Kamilya
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex or run pdflatex note.tex twice.
The bibliography is in note.tex.

Use Python 3.9 or later with assertions enabled.
python3 verify.py
python3 allstates.py

The first program computes the finite-state return graphs for each multiple
of three through 36. It prints the number of reachable pairs, the number
of edges explored, the size of the returning set and the maximum least
period. The second program enumerates adjacent pairs for all return times
from 1 to 24 without a support restriction. It prints the sizes after
successive deletions and the least common multiple of surviving orders.
Section 3 explains the two calculations. The linked Lean declarations
cover the finite nine-to-three implication and the two negative answers.

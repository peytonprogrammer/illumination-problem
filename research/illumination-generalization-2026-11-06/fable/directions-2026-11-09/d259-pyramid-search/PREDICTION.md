# d259 prediction (written before the run, 2026-11-29)

Daniel approved the bounded pyramid search on 2026-11-29 ("ok sure, do 1").

Search: mask-761 pyramid rooms with all inner sizes at most 10, outside the reviewed region wb <= ud. For each inner tuple, two outer choices: the smallest one (V = z+1, q = 1, f = a+1) and Astra's exact congruence choice from t10-pyramid-2.md. Test: onepass.py lists on both axes.

- Astra's mask761-proof.md (unreviewed, solver UNSAT reproduced by the coordinator with cvc5 1.4.2 and Z3 5.4.1) says no both-miss room exists.
- P(the search finds a both-miss room) = 5%. A find refutes the proof's derivation.
- Budget: 60 CPU-minutes on local cores. Stop at the budget even if incomplete; report the bound reached.

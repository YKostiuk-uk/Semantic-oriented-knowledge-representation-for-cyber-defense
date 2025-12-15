Algorithm A2: STM_UpdateDecay(stm_buffer, ssi_facts, t_now, Δt, decay_fn, max_N)

Input:
  stm_buffer  // list of (fact, timestamp, weight)
  ssi_facts   // new SSI facts from Algorithm A1
  t_now       // current time
  Δt          // sliding window size
  decay_fn    // e.g., weight = exp(-λ * age)
  max_N       // max number of stored evidences

Output:
  stm_buffer  // updated buffer with decayed weights

Steps:
1: // drop expired facts
2: stm_buffer ← {(f, t, w) in stm_buffer | (t_now - t) ≤ Δt}

3: // apply decay to remaining
4: for each (f, t, w) in stm_buffer do
5:    age ← t_now - t
6:    w   ← decay_fn(age)
7: end for

8: // insert new evidences with initial weight 1.0
9: for each fact f in ssi_facts do
10:    stm_buffer ← stm_buffer ∪ {(f, t_now, 1.0)}
11: end for

12: // keep buffer bounded
13: stm_buffer ← KeepTopByWeightOrRecency(stm_buffer, max_N)

14: return stm_buffer

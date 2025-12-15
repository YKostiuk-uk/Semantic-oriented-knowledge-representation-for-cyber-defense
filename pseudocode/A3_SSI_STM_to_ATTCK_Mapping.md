Algorithm A3: Map_SSI_STM_to_ATTCK(ssi_facts, stm_buffer, attck_rules, thresholds)

Input:
  ssi_facts     // current SSI predicates
  stm_buffer    // STM evidences within Δt (with weights)
  attck_rules   // each rule: (required_SSI, STM_conditions, technique_id, score_fn)
  thresholds    // θ1..θk for counts/rates/periodicity/etc.

Output:
  attck_hypotheses  // list of (technique_id, confidence, evidence)

Steps:
1: attck_hypotheses ← ∅

2: for each rule R in attck_rules do
3:    if RequiredSSI_Present(R.required_SSI, ssi_facts) then
4:        metrics ← ComputeSTM_Metrics(stm_buffer, R)
            // examples: failed_auth_count, unique_dst_ports, conn_rate, periodicity_score
5:        if CheckConditions(metrics, R.STM_conditions, thresholds) then
6:            conf ← R.score_fn(ssi_facts, metrics, stm_buffer)
7:            evidence ← BuildEvidenceTrace(R, ssi_facts, metrics)
8:            attck_hypotheses ← attck_hypotheses ∪ {(R.technique_id, conf, evidence)}
9:        end if
10:   end if
11: end for

12: return RankByConfidence(attck_hypotheses)

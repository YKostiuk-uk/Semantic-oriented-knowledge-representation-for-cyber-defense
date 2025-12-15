Algorithm A4: Build_XAI_Explanation(decision, rules_fired, ssi_facts, stm_evidence, xai_method)

Input:
  decision      // final incident label / ATT&CK technique / action
  rules_fired   // set of reasoning rules that triggered the decision
  ssi_facts     // semantic facts used
  stm_evidence  // temporal metrics/patterns used
  xai_method    // SHAP/LIME or rule-trace explanation mode

Output:
  explanation   // human-readable explanation packet

Steps:
1: trace ← ExtractRuleTrace(rules_fired)
2: context ← SummarizeSSIandSTM(ssi_facts, stm_evidence)
3: if xai_method == "rule-trace" then
4:    explanation ← Format(trace, context)
5: else
6:    feature_importance ← RunXAI(xai_method, decision)
7:    explanation ← Format(trace, context, feature_importance)
8: end if
9: return explanation

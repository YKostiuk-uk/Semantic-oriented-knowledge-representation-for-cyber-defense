Algorithm A1: PSI_to_SSI_Transform(psi_event, frame_catalog, ontology, normalization_rules)

Input:
  psi_event            // raw SOC/SIEM telemetry record (PSI)
  frame_catalog        // frame templates with slots
  ontology             // concepts/relations constraints
  normalization_rules  // PSI-field → SSI-predicate mapping rules

Output:
  ssi_facts            // set of SSI predicates + frame-slot assertions

Steps:
1: parsed ← ParseAndValidate(psi_event)
2: norm   ← Normalize(parsed, normalization_rules)
     // examples: port→service, protocol normalization, identity normalization
3: frame  ← SelectFrame(frame_catalog, norm)
4: slots  ← FillSlots(frame, norm)
5: ssi_facts ← ∅

6: for each slot in slots do
7:    pred ← SlotToPredicate(slot, ontology)
8:    if IsConsistent(pred, ontology) then
9:        ssi_facts ← ssi_facts ∪ {pred}
10:   end if
11: end for

12: ssi_facts ← SemanticCompression(ssi_facts)
     // remove redundant/inessential facts; keep essentials for reasoning

13: return ssi_facts

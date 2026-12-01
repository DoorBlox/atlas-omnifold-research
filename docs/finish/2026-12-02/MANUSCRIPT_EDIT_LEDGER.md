# Manuscript edit ledger

The complete exact before/after spans are recorded in [MANUSCRIPT_EDIT_LEDGER.json](MANUSCRIPT_EDIT_LEDGER.json). Parent paragraph numbers count direct body paragraphs from zero, excluding table paragraphs.

| Operation | Parent paragraph | Section | Question answered | Reason |
| --- | --- | --- | --- | --- |
| 1 | 5 | Introduction | What is unfolding, and why is it needed? | Clarify the opening definition without adding a new method claim. |
| 2 | 6 | Introduction | Why can this study reuse the published measurement? | Make the downstream use explicit. |
| 3 | 9 | Introduction | What does the table represent? | Use consistent terminology. |
| 4 | 9 | Introduction | How many independent summaries does a normalized four-cell table contain? | The two coordinates are fractions, not entire marginal distributions. |
| 5 | 11 | Introduction | What questions does the study answer? | Keep the research-question framing consistent with the abstract. |
| 6 | 14 | Methods | What are the actual source data? | Replace an ambiguous description of the input. |
| 7 | 15 | Methods | Which records were used to calculate the results? | Describe the completed analysis directly. |
| 8 | 16 | Methods | What population and normalization do the reported fractions describe? | Clarify the distinction between a selected shape and an absolute cross section. |
| 9 | 22 | Methods | How is the binary-indicator covariance defined? | Remove future tense from a completed calculation. |
| 10 | 22 | Methods | How is the association contrast computed? | Describe the reported calculation as completed. |
| 11 | 23 | Methods | When is the log-odds expression defined? | State the positivity condition for the entire table. |
| 12 | 23 | Methods | How is an unfolded-minus-reference contrast defined? | Use direct method wording. |
| 13 | 34 | Methods | What distinguishes full and four-bin source models? | Explain the count-level alternative without implying independent normalized fractions. |
| 14 | 36 | Methods | Who supplied the known-target comparison? | Identify the experimental source and distinguish it from the student author. |
| 15 | 40 | Results | What does normalization imply for the cell contrasts? | Correct an awkward expression while preserving the numerical identity. |
| 16 | 55 | Results | Where can the association calculation be checked? | Give the exact existing public code path. |
| 17 | 68 | Results | What does this particular pseudodata comparison establish? | Avoid an unqualified claim of general correctness from one case. |
| 18 | 74 | Discussion | What is the bounded contribution relative to ATLAS? | Explicitly credit existing multivariate work and prevent an inflated novelty claim. |
| 19 | 76 | Discussion | What can be concluded from the nominal-generator comparison? | Clarify the descriptive interpretation. |
| 20 | 84 | Discussion | How should the pseudodata residuals be interpreted? | Keep the descriptive single-case interpretation explicit. |
| 21 | 88 | Limitations | What important validation remains unavailable? | Use the same coverage terminology as the methods. |
| 22 | 91 | Conclusion | What is the main descriptive finding? | Avoid suggesting that cells were altered to manufacture an explanation. |
| 23 | 91 | Conclusion | What does the second association coordinate add? | Describe the observed change without a causal or inferential overclaim. |
| 24 | 92 | Conclusion | How robust is the reported precision? | Connect the conclusion to the actual sensitivity calculation. |
| 25 | 96 | Acknowledgments | Whose public data support the study? | Move unresolved personal declarations to the separate author checklist. |
| 26 | 97 | Acknowledgments | What work belongs to ATLAS and what work belongs to this study? | Retain supported attribution and avoid embedding invented or unfinished personal declarations in the paper. |
| 27 | 0 | Title | Who is the student author? | Use only the author name and class explicitly supplied by the user. |
| 28 | 18 | Methods | How were cutoffs chosen and why are cells unequal? | Make the existing generator-only weighted-median implementation and integer tie handling explicit. |

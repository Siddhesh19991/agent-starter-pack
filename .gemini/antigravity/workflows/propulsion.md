# Workflow: Propulsion (The Ralph Wiggum Loop)

This workflow defines the recursive self-improvement loop for Polecat agents. It ensures that code is not just "written" but "harnessed" for quality and legibility.

## The Cycle

### 1. Implementation (Stage 1)
- Polecat implements the surgical fix or feature according to the Bead.
- **Rule**: If logic is added, a unit test MUST be added to `tests/`.

### 2. Pre-Flight Self-Review (Stage 2)
- Polecat performs a quick "sanity check" of its own diff to catch obvious hallucinations or formatting errors. 
- **Goal**: Minimize the number of times the **Witness** has to send work back.

### 3. Evidence Capture (New Ritual)
- **Manual Verification**: Polecat MUST document at least one successful manual interaction (e.g., a CLI command output or a JSON response).
- **Visual Evidence**: For UI changes, capture a screenshot or recording.
- **Storage**: Append this evidence to the `witness_report` or a new `evidence_logs` field in the Bead. This is the "fuel" for the Ambassador's final PR.

### 4. Submission & Witness Hand-off (Stage 4)
- Polecat marks the Bead as `done`.
- **The Ritual**: The **Witness** is then automatically (or manually) triggered to perform the final, definitive review.
- **Fail?** Witness adds a report, and the cycle restarts at Stage 1.
- **Pass?** Witness archives the Bead.

## Benefits
- **Zero-Waste**: Witness only spends time on "polished" work.
- **Resiliency**: Double-layered review (Self + Witness) ensures "Stage 8" reliability.

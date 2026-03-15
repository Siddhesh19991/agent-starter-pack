# Workflow: Create Pull Request

This ritual documents how to bridge local verified changes to a GitHub Pull Request.

## 📦 Prerequisites
- **gh CLI** must be authenticated.
- **Witness Report** must be available in the Bead or a recent archive.

## 🚀 Ritual Steps

1.  **Branch Creation**:
    - Identify the unique ID of the Convoy or Bead.
    - Create a branch: `git checkout -b feature/<bead_id>-<slug>`
    - Stage and commit: `git add . && git commit -m "feat: <summary>"`

2.  **Metadata Gathering**:
    - Read the `task.md` and relevant Bead JSON files.
    - Extract the `witness_report` for the "Proof of Verification" section.
    - If any images/recordings were generated during the **Propulsion Loop**, locate their absolute paths.

3.  **PR Body Construction**:
    - **Summary**: High-level goal.
    - **Changes**: Bulleted list of modified files.
    - **Verification**: Copy/Paste the Witness's verdict.
    - **Visuals**: (Mandatory for UI changes) Embed screenshots or recordings. Use absolute paths to local files or upload to a persistent store if configured.
    - **Screenshot Protocol**: If no screenshots were taken during verification, the Ambassador should briefly spawn a sub-agent to capture the current state of affected UI components.

4.  **Dispatch**:
    - Push to origin: `git push origin feature/<bead_id>-<slug>`
    - Run: `gh pr create --title "<Summary>" --body "<ConstructedBody>"`

5.  **Conclusion**:
    - Post the PR URL to the user.
    - Move all related Beads to `tasks/archived/`.

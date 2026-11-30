# Instructor go/no-go rehearsal

Test the exact course revision to be handed to learners, not only the deployed portal.
Use an ordinary learner Google account on a hosted Colab CPU runtime and a
separate GitHub rehearsal repository. Use only the supplied synthetic dataset.

1. Open Day 1 from the portal, select the documented compatible runtime and run
   setup. Record the source revision actually loaded, runtime label, Python and Java
   versions. Freeze the cohort source, or pin a cohort tag
   at launch, and check that it matches the execution record. Merely pinning the
   notebook URL does not pin a default-branch clone.
2. Run each day's notebook in order. Save the executed notebook with outputs and the
   small extracted evidence bundle to GitHub. Save that day's handoff on Drive.
   Open the committed files to confirm the save, rather than relying on the pop-up.
3. Reset the runtime between days. On Day 4 also rehearse a stale local workspace
   with your complete Day 3 backup. Verify the notebook selects the backup in a
   separate workspace and leaves the old files intact. Try opening Day 5 without
   a completed Day 4 backup; it must explain what is missing rather than continue.
4. On Day 4 record distribution setup, broker readiness, the stream/restart, and
   quality-gate results separately. Confirm Day 5 consumes the approved Day 4
   outputs. Check stable values against [the contracts](EXPECTED_OUTPUTS.md).
5. Confirm that a learner can complete the guided Python tasks, restore and save
   the project, with no time limit. Timing notes are optional for teaching planning
   and are not a release or grading criterion.
6. Before sending learners the link, verify that a signed-out browser can open both
   the expected results and the separately published observed results, which must
   identify the validated revision and execution host.
7. After pushing the completed rehearsal project, copy its commit SHA into a
   rehearsal submission message and verify the evidence can be inspected. Confirm
   the real cohort's private submission channel and deadline before announcing it.

Keep a separate, dated evidence record (revision, host,
outcomes, and non-sensitive report links). Passing local tests or having matching
values in the reference JSON does not stand in for this rehearsal.

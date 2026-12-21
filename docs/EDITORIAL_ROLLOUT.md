# Editorial rollout
Target: review 257 existing articles and write 200 additional articles. Do not generate filler to meet counts. Preserve live originals. Review historical source posts before finalizing the brand voice. New drafts need distinct research and examples; do not backdate. Work in batches of ten, checking sources and overlap. The CLI gate requires a registry entry keyed by article ID with path, sha256, reviewer and nine boolean checks (accuracy, usefulness, voice, originality, sources, chronology, rights, format). Only a human-approved exact revision may be registered. This is an approval control, not an AI detector. The registry is intentionally empty. The revised local AI article requires fresh review; the old test-draft pin no longer matches. Existing manual Blogger drafts are not modified.

## Depth review

The exact revision needs a human reviewer to set the following checks to true in the review record.

- `accuracy`, `usefulness`, `voice`, `originality`, `sources`, `chronology`, `rights`, `format`, `depth`

For depth, the reviewer should be able to explain the mechanism in their own words, interpret a worked example and name one change that would alter the advice. Test this against the prose, including any expected output. Return unexplained steps to the writer. Changing a revision invalidates the review. The publishing code checks the recorded decision and digest. It cannot judge the quality of the prose.

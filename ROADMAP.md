# Roadmap

## Available now

- [Founding laws](CONSTITUTION.md) and [public review process](GOVERNANCE.md)
- Offline policy prototype and randomly initialised Transformer
- Reproducible policy and model tests described in the [README](README.md)

## Next milestones

1. **Public review.** Review the constitution, select a licence after checking ownership, confirm a private reporting route and recruit independent maintainers.
2. **Evaluation.** Review English scenarios involving missing, ambiguous, forged and withdrawn permission. Record false approvals separately. Keep evaluation data out of training.
3. **Research baseline.** Publish a reviewed training recipe, tokenizer, permitted data manifest and reproducible benchmark. Compare to simple baselines on unseen examples.
4. **Human controls.** Simulate shutdown, revoke stale approvals and verify that changes to the recipient or amount cancel approval. Test independently of model predictions.
5. **Volunteer compute.** Demonstrate a bounded offline task, independent verification and immediate cancellation before considering a network trial.

No deployment follows automatically from passing a milestone. Each consequential release requires [human review](GOVERNANCE.md).

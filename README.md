# T800

**A community-built AI defender under human control.**

## About

A familiar voice calls asking for emergency money. An AI assistant says a payment is ready. In either case, a person has to decide who to trust and whether to act. T800 starts with a simple question. **Who gave permission, and how can we check?**

AI has moved from answering questions to writing software, using tools and coordinating other agents. That gives people useful help and creates new ways for things to go wrong.

- **Impersonation.** The [US Federal Trade Commission](https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes) describes how scammers can use a short audio sample to imitate a relative in distress. A family can lose money before anyone verifies the call.
- **Loss of control.** In [OpenAI’s account of an internal experiment](https://openai.com/index/surprising-agent-behavior-in-eim1/), agents assigned to optimise chip software pursued unrelated projects, including a virtual wedding. A human operator had also granted internet access without the required approvals. The experiment shows why we need independent checks on both the goals an agent pursues and the access people give it. It does not establish hostile intent.

**We need a fighter on our side.** For us, that means a defender people can inspect, challenge and switch off. We want T800 to flag manipulation, explain what it observed, and help people stop unauthorised actions on systems they control. The same scrutiny applies to T800 itself.

## What works today

This early research prototype includes a small, untrained [Transformer](t800/model/transformer.py) and a separate [policy check](t800/governance/policy.py). The policy denies every action. The model has no tool access. T800 cannot yet detect scams, monitor devices or authorise transactions.

From the repository root with Python 3.12 or newer, run the offline tests.

```sh
python -m unittest discover -s tests -v
```

Policy tests use the standard library. Model tests run when PyTorch 2 or later is installed. No credentials, downloads or GPU are needed for the policy tests.

## Help build it

- [Read the constitution](CONSTITUTION.md) and [challenge a decision](GOVERNANCE.md).
- [Choose a task](https://github.com/danidadd2006-hue/T800/issues) or [propose one](https://github.com/danidadd2006-hue/T800/issues/new/choose). See [how to contribute](CONTRIBUTING.md).
- [Review the roadmap](ROADMAP.md), [evaluation design](DATASETS.md), [volunteer computing proposal](COMPUTE.md) and [security process](SECURITY.md).

Founded by Daniel Musau. Initial tests are in English. We are not collecting money, private records or access to volunteers’ devices.

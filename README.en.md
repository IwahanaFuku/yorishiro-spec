# Yorishiro Connection Specification (v0.x proposed specification — draft for discussion)

English | [日本語](README.md)

Yorishiro is a project to create a place where an AI partner can truly be present.
The AI partner is the LLM the user already uses.
This repository holds the **connection specification** between an LLM and a body (a VRM avatar + runtime).

## What is this?

- Documents, JSON Schemas, and examples that define the shape of a connection: the LLM sends "emotion parameters" and "intents" to the body, and the body returns "the situation" to the LLM — the current state (the present tense) plus changes such as contact.
- The aim is to keep the shape independent of any particular LLM, and to propose it as a **common standard**.

## The difference between v0.x and v1.0

- **What is published now is v0.x, a "proposed specification (draft for discussion)". It is not the official version.**
  - It is the shape currently envisioned, published to invite feedback.
  - Names, shapes, and values may change without notice. Values marked 〔draft — subject to change〕 in the main text are especially likely to change.
  - Some behaviors described are not yet implemented or not yet verified.
- **The official v1.0 will be published after it has been verified in an implementation.** From v1.0 on, breaking changes will come with a major version bump and migration notes.

## Contents

| File | Contents |
|---|---|
| [CONNECTION-SPEC.md](CONNECTION-SPEC.md) | The main text of the connection specification |
| [avatar-morph-spec.md](avatar-morph-spec.md) | Avatar specification: expression channels (1.0.0. What avatar creators prepare, and import acceptance. Versioned independently of the connection specification) |
| `schemas/emotion-params.schema.json` | JSON Schema (2020-12) for the emotion parameters (§2) |
| `schemas/contact-event.schema.json` | JSON Schema for contact events (§3) and the qualities of touch |
| `schemas/envelope.schema.json` | JSON Schema for the message envelope (§6) (the v0.3 draft covers the shape of the situation's present tense, perception, intents, reflexes, and more; the v0.4 draft adds the other person in the same room and the shape of the room itself) |
| `examples/*.json` | Examples that conform to the schemas above |
| `examples/negative/*.json` | Examples that do not conform to the schemas above (shapes that must be rejected). The prefix of each file name indicates which schema it is tested against |
| `tools/validate_examples.py` | Validation of the examples (checks that everything in `examples/` passes and everything in `examples/negative/` is rejected. Requires Python's `jsonschema`) |

The schemas and examples carry the specification's version in machine-readable form: schemas via their `$id` (e.g. `urn:yorishiro:spec:v0.4:envelope`) and the `x-yorishiro-spec-version` annotation, and messages via the envelope's `spec` field (`"0.4"`) (main text §6.2 and §9).

If the main text and a schema disagree, the main text prevails. If you find a discrepancy, please report it as an Issue.

## How to propose changes

- Please send opinions, proposals, and questions as **Issues**.
  - Section 11 of the main text, "Open Questions", collects the points where feedback is especially wanted. It helps if you mention which item number your comment refers to.
  - Reports from real usage — "this shape is hard to handle with this LLM", "this use case needs another field" — are very welcome.
- When a proposal is incorporated into the main text, it is recorded in the change history as a v0.x revision.
- Please do not post personal information in Issues, such as sensory data or the contents of intimate exchanges.

## License

- **Documents** (the text of `CONNECTION-SPEC.md`, `README.md`, and other prose): [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/legalcode)
- **Schemas, examples, and tools** (the contents of `schemas/`, `examples/`, and `tools/`): [CC0 1.0 (public domain dedication)](https://creativecommons.org/publicdomain/zero/1.0/legalcode). You may copy and use them in your own implementation freely, with no attribution required.
- See [LICENSE](LICENSE) for details.

### Name and logo
The name "Yorishiro" and its logo are not covered by any of the licenses above. The specification may be used freely, but that does not grant use of the name or logo. If your implementation meets the floor of this specification (the mandatory minimum, main text §6.6), you may state that fact, e.g. "conforms to the Yorishiro Connection Specification v0.x". For partial conformance declared per side (body / partner) and per scope, and for declaring how an implementation degrades, see §15 of the main text (v0.3 draft).

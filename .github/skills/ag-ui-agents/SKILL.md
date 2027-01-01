---
name: ag-ui-agents
description: Use when changing, reviewing, or explaining this repository’s planner/coder/reviewer profile catalog, source snapshot, or related validation; not for implementing or operating an AG-UI runtime.
---

# ag-ui-agents repository skill

This repository describes itself as a catalog of textual planner, coder, and reviewer profiles for issue classification, planning, and human review. The README says it contains no executable runtime. Treat it as a profile/catalog snapshot, not as a production-ready autonomous agent, an implementation of an external service, or evidence of real photonic/quantum execution.

## Workflow

1. Read the repository `README.md` and applicable repository instructions first. Identify whether the task concerns a profile, catalog structure, source provenance, or validation.
2. For profile/catalog work, inspect `catalog.json` and only the relevant material under `upstream/AG-UI/agents/`. Keep edits limited to the requested scope; preserve the distinction between this versioned snapshot and its upstream source. Consult `SOURCE.md` and `LICENSE.md` before changing provenance or copied-source notices.
3. Make no assumptions about npm exports, callable APIs, agent execution, or behavior beyond what repository documentation and files explicitly establish. The README names `@alexandrepedrosaai/ag-ui-agents` as the consumer package context, but package behavior must be confirmed from available documentation rather than inferred.
4. Verify proportionally to the change. For syntax-only requests, use syntax/static checks only; do not imply runtime, external-service, or hardware validation. If a catalog/profile change warrants the repository’s documented unit checks and dependencies are available, the README gives `python -m unittest discover -s tests -v`; report the exact command and result. Do not describe a test as having run unless it did.
5. For benchmark or performance requests, first determine whether the requested measurement is meaningful for a textual catalog. Avoid expensive or hardware-affecting workloads unless explicitly asked, and distinguish static observations from measured runtime results.

## Scope and reporting

Do not turn a profile/catalog task into an unrequested runtime, deployment, integration, or hardware implementation. Do not claim that upstream workflows, dependencies, services, or capabilities exist unless verified in the repository.

In the final report, summarize the change or finding, cite the relevant file paths, and state the verification performed with its exact outcome. Explicitly call out unverified assumptions and limitations, especially when work covered only syntax/static content and not runtime or hardware behavior.

## Zenith Training and Brainwave Inference Context

- Perform model training locally in the configured Zenith environment. Project Brainwave is an FPGA target for inference with an already-trained model; it is not a training accelerator.
- Keep training, model conversion/compatibility, and inference/deployment as separate stages. Treat Brainwave as a possible inference destination only after training has produced an identified artifact.
- Do not assume a Zenith runner, hardware details, commands, data or artifact paths, resource limits, Brainwave model format, compiler/runtime, endpoint, service, or credentials. Follow only configuration documented in the project or explicitly supplied by the user; identify missing requirements instead of guessing.
- Do not start or resume training, consume compute, incur costs, deploy, or invoke inference unless explicitly requested and the relevant authorized configuration is available. Do not claim target compatibility or successful execution without validation evidence.
- Protect datasets, checkpoints, model artifacts, and credentials; keep them in authorized locations, preserve existing outputs, and respect applicable data/model licenses and approvals.

# Source and adaptation scope

This skill adapts Joseph's refactoring guide in PufferAI/PufferLib. The requested
file describes source simplification and C/CUDA style; its filename does not
describe an issue-management workflow.

## Pinned upstream

- Requested source: [SKILL_ISSUES.md on 5.0](https://github.com/PufferAI/PufferLib/blob/5.0/SKILL_ISSUES.md).
- Imported revision: [ea7f989371270d2948f96728bda8aec5e7634a4c](https://github.com/PufferAI/PufferLib/commit/ea7f989371270d2948f96728bda8aec5e7634a4c).
- Immutable guide: [SKILL_ISSUES.md](https://github.com/PufferAI/PufferLib/blob/ea7f989371270d2948f96728bda8aec5e7634a4c/SKILL_ISSUES.md).
- Guide Git blob: ba4f2e7742ff6925b945f6d220528940a51c4f92.
- [Local upstream copy](upstream-SKILL_ISSUES.md) is unchanged.
- Upstream [MIT license](https://github.com/PufferAI/PufferLib/blob/ea7f989371270d2948f96728bda8aec5e7634a4c/LICENSE),
  copyright (c) 2022 PufferAI, is retained unchanged in [LICENSE.txt](../LICENSE.txt).
- License Git blob: daee191768799a9dc7c7053862dcdb77062b77fd.

## What the integration adds

The operational skill retains the source objective, five-pass order, general
style, and C/CUDA preferences. The pack adds discoverable metadata, local
installers, validation, review cases, and a focused baseline/reporting workflow.

The source's behavior/performance/determinism objective takes precedence over a
mechanical deletion rule. For use outside PufferLib, the adaptation explicitly
preserves observable validation and error handling, callback and public
interfaces, semantic qualifiers, memory ownership, and numerical operation order.
Assertion replacement applies to internal invariants; process-exit memory
reclamation applies to process-lifetime state.

CUDA C99 means C-oriented style within a CUDA build. The source's disabled-warning
assumptions are conditional on the target build. The skill does not change
compiler flags merely to permit shorter code.

Use this skill for a bounded refactoring pass within the existing architecture.
The pack's broader architecture, delivery, and productization skills retain their
own responsibilities. Installing this skill copies guidance and support files; it
does not install PufferLib, a CUDA toolchain, or a dependency.

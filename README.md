# Pooper Scooper Bot

An affordable outdoor robot that picks up dog waste and (later) spot-cleans the
ground — an outdoor robot vacuum and mop for the yard.

**Current phase:** Phase 1 — manual collection mechanism (design, not yet built).

## Start here

- [`docs/current-design.md`](docs/current-design.md) — **current design, read first**
- [`docs/design-review.md`](docs/design-review.md) — V1→V4 review: problems found and fixes
- [`docs/project-brief.md`](docs/project-brief.md) — goals, constraints, phases (working draft)
- [`docs/phase1-collection-mechanism.md`](docs/phase1-collection-mechanism.md) — mechanism review and recommended concept
- [`docs/measurements.md`](docs/measurements.md) — measurements needed from the real tools and yard
- [`docs/phase1-build-and-test.md`](docs/phase1-build-and-test.md) — test rig build and test guide
- [`hardware/phase1-test-rig-bom.md`](hardware/phase1-test-rig-bom.md) — test rig parts list
- [`docs/washing-notes.md`](docs/washing-notes.md) — washing baseline and test plan (later phase)
- [`docs/decisions.md`](docs/decisions.md) — decision log

## Repository layout

| Folder | Contents |
|---|---|
| `cad/` | FreeCAD models and assemblies (`.FCStd`), exported STEP |
| `cad/scripts/` | Python scripts that generate parametric CAD |
| `docs/` | Requirements, engineering decisions, assembly instructions |
| `hardware/` | Component specs and bills of materials |
| `electronics/` | Wiring diagrams and electrical design |
| `firmware/` | Microcontroller code |
| `software/` | Vision, navigation, robot control, companion app |
| `tests/` | Mechanical, electrical and software test records |
| `references/` | Photos and manufacturer specs |

## CAD workflow

CAD is done in FreeCAD through Claude Code running on the desktop with the
[FreeCAD MCP addon](https://github.com/neka-nat/freecad-mcp):

1. Open FreeCAD, switch to the **MCP Addon** workbench, click **Start RPC Server**.
2. In this folder, run `claude`.

Conventions for CAD work are in [`CLAUDE.md`](CLAUDE.md).

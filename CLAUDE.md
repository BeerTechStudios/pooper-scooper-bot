# Notes for Claude

Yard robot that collects dog waste. **Start with `docs/current-design.md` (single source of truth) and `docs/design-review.md`.** Then read `docs/project-brief.md` for goals and
constraints, `docs/phase1-collection-mechanism.md` for the current design work and
`docs/decisions.md` before proposing anything that contradicts an earlier decision.

## Ground rules

- **Never invent dimensions for real parts** (the Pawler tray, rake, spade,
  handles, purchased hardware). If a value isn't in `docs/measurements.md` or a datasheet in
  `references/`, use a clearly named provisional parameter and say it's provisional.
- **No 3D-printed parts by default.** The owner has no printer yet but would buy one
  if it saves money; when a printed part would clearly help, explain why and offer
  a hand-tool alternative.
- Prefer standard hardware: aluminum tube/flat bar, sheet metal, stainless, nuts
  and bolts, pipe/conduit clamps, hinges, brackets, drawer slides. Wood is fine for
  test fixtures.
- Avoid overengineering. Add complexity only when a test shows it's needed.
- Challenge assumptions — the owner wants an engineering collaborator, not a yes-man.
- Don't recommend purchases until the configuration and key dimensions are settled.
- Record decisions in `docs/decisions.md`.

## CAD conventions (FreeCAD via MCP)

- Metric (mm) internally. Model inch hardware at its true size converted to mm and
  name it by its real spec (e.g. `bolt_1-4-20x2in`).
- Drive every model from a spreadsheet named `Params` with columns
  `name | value | unit | status | source`, where status is
  `measured`, `provisional` or `derived`.
- Prefer generating models with Python scripts saved in `cad/scripts/` so they're
  reproducible and diffable; save the resulting `.FCStd` in `cad/`.
- Export STEP for assemblies that others may need. Don't export STL unless asked.
- Represent moving joints with parameters (arm angle, slide extension, scraper
  angle) so the range of motion and collisions can be checked.
- Commit CAD files and scripts together, with a message saying what changed.

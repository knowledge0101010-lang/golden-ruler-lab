# Security

## Reporting

Report suspected vulnerabilities privately via GitHub Security Advisories
(repository **Security** tab → *Report a vulnerability*) instead of a public
issue. Include the command, input file, and observed effect. Do not include
real credentials or tokens in a report.

## Scope and trust boundaries

- `geumcheok translate` / `lex` / `motif` only read the file you name.
  `translate` writes the converted output next to the input
  (`.ido` → `.cj`, or `.hgl` with `--host han`), overwriting an existing
  file of that name.
- `geumcheok run --host cangjie` executes the local Cangjie toolchain
  (`cjpm build` / `cjpm run`) on the converted source and overwrites the
  tracked `smoke_cjpm/src/main.cj`. If a local SDK env script exists at one
  of the known owner-layout paths, it is `source`d first — only run this on
  a machine whose local files you trust. Without `cjpm` it writes only the
  `.cj` conversion and exits with code 2.
- `geumcheok run --host han` runs `cargo run` in a sibling `zodiac-lab/han`
  checkout if present; that code is outside this repository.
- The clean-room contracts under `cleanroom/` are link/metadata cards only:
  no model weights, no upstream source, and the smoke scripts only run the
  local `engines/dispatch.py` against each `CONTRACT.json`.
- Never commit secrets. `.env` files are git-ignored; the translator does
  not need any credentials.

# Browser app delivery

Master now selects Productization 2.0 at the start of app work. The old skill lives in the archive. Full pack upgrades leave customized copies of the retired skill in place.

- All 29 active skill validators, 21 Productization tests, 8 catalog tests and the Bash and PowerShell install tests passed on Linux. Run `python3 validate-pack.py` and `python3 test_install_pack.py` to repeat the pack checks.
- Chrome on Linux downloaded a sample ZIP and reopened an edited file offline in a fresh browser. The Linux shell entry opened the same GUI. A separate agent using the installed pack reproduced the portable workflow.
- Art Bot served as a read-only example of a failed launch path. Actual macOS and Windows launch, OS trust and native setup still require target systems for each app.

## Decisions skill

Created Goosnav Decisions to separate user directions from agent choices. Validated pack, catalog, skill structure and an isolated installation. Review cases cover supersession, scope, private records, read-only work and missing alternatives.

## Marketing

Marketing handles campaign work from private files. Marketing Infrastructure adds optional, portable SQLite snapshots. Each installs alone. Master, the catalog and the pack entry points route both.

- All 37 skill validators, pack validation, eight catalog tests and the Bash install test passed on Linux. PowerShell received structural checks only because pwsh was unavailable.
- All eight tests in `python3 test_marketing.py` passed from the source and isolated Bash installations. Fictional trials verified a backup and restore, suppressed domain aliases and a profitable but undersampled creative.
- The local workflows are complete. Live connectors, schedules and channel writes remain environment-specific. No provider account or actual campaign was used.

## Architecture Reset

Added `goosnav-architecture-reset` as a primary skill. Master routes repeated failures and design feasibility questions to it. The worked examples cover coloring existing art, a staffing report and an offline inventory scanner.

- The standalone Bash and PowerShell installers produced identical copies on Linux. The macOS command wrapper ran under Bash on Linux. Native macOS and Windows were untested.
- In isolated trials, agents replaced a lossy staffing calculation (2 of 8 independent checks passed before, 8 of 8 after), corrected a stale badge print without changing the renderer and identified the missing source photo in a planning request.
- A spot ink trial checked exact winners for 1,092 vote sequences and verified that no call reached the simulated generative fallback.
- All 38 skill validators, `python3 validate-pack.py`, both pack install tests and all eight Master catalog tests passed. The installed skill and Master matched their sources.

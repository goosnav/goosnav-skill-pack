# Browser app delivery

Master now selects Productization 2.0 at the start of app work. The old skill lives in the archive. Full pack upgrades leave customized copies of the retired skill in place.

- All 29 active skill validators, 21 Productization tests, 8 catalog tests and the Bash and PowerShell install tests passed on Linux. Run `python3 validate-pack.py` and `python3 test_install_pack.py` to repeat the pack checks.
- Chrome on Linux downloaded a sample ZIP and reopened an edited file offline in a fresh browser. The Linux shell entry opened the same GUI. A separate agent using the installed pack reproduced the portable workflow.
- Art Bot served as a read-only example of a failed launch path. Actual macOS and Windows launch, OS trust and native setup still require target systems for each app.

## Decisions skill

Created Goosnav Decisions to separate user directions from agent choices. Validated pack, catalog, skill structure and an isolated installation. Review cases cover supersession, scope, private records, read-only work and missing alternatives.

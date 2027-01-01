# Check an inventory against observations

From this skill's folder run `python3 scripts/check_coverage.py inventory.json results.json` with paths to two private working files. The [checker](../scripts/check_coverage.py) uses the Python standard library. It reads the files and never runs the reviewed product.

Freeze the inventory independently as described in the [system review](system-review.md). Use a candidate ID that distinguishes uncommitted or rebuilt versions too. Set `complete` to false for a partial inventory. List all in-scope paths once under `files`. Map them to one or more module IDs. Each named connection or transition gives producer and consumer IDs. Declare a separate outcome for each required observation, including both interaction and appearance for an interface.

`inventory.json`

```json
{
  "candidate": "cli-18",
  "complete": true,
  "files": ["greet.py", "cli.py"],
  "modules": {"greet": ["greet.py"], "cli": ["cli.py"]},
  "connections": {"print": ["greet", "cli"]},
  "outcomes": {"stdout": "output"}
}
```

`results.json`

```json
{
  "candidate": "cli-18",
  "modules": {
    "greet": {"status":"passed","method":"contract","expected":"Hello","observed":"Hello","evidence":"test_greet","rejected":"Goodbye failed equality"},
    "cli": {"status":"failed","method":"contract","expected":"write supplied text","observed":"wrote Goodbye for Hello","evidence":"test_write"}
  },
  "connections": {"print":{"status":"unverified","reason":"integration runner unavailable"}},
  "outcomes": {"stdout":{"status":"failed","method":"output","expected":"Hello","observed":"Goodbye","evidence":"packaged CLI stdout capture 18"}}
}
```

Use `contract` for modules, `integration` for connections and the declared method for outcomes. Choose `output` for actual content or persistent state, `interaction` for operating controls, `visual` for inspecting rendered views, `play` for gameplay and `playback` for motion or audio. A passed observation needs a real rejected counterexample. Failures need the expected and observed result and evidence. Record an unverified item with a reason.

The example exits 1. Exit 0 means all declared entries have passing records. Exit 1 indicates a failure or gap. Exit 2 indicates invalid input or a mismatched candidate. No exit code can prove that the inventory was honest, the tests were meaningful, the artifacts were inspected or the release is ready.

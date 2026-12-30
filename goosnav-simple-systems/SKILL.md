---
name: goosnav-simple-systems
description: Prevent overengineering in a new design or simplify a working system that has grown hard to change, run or debug. Use to cut unnecessary abstractions, services, dependencies, agent harnesses, memory systems and orchestration. Compare a direct solution with the current or proposed stack and preserve the guarantees that matter.
---

# Goosnav Simple Systems

**What would break if we left this part out?** Ask before adding a layer and again when its original reason may have expired. A good answer names a specific lost capability, failure or cost. “We might need it later” is a reason to wait.

## Start with the direct route

Follow one real input to the result someone uses. Where does the authoritative state live? Who can change it? What must survive a failure? Respect the user's explicit constraints. Keep a review or a plan read-only.

Sketch the shortest route you would trust with that job. Try an existing operation, a function in the current process, an ordinary file, a SQL query or an existing API. Prefer familiar interfaces that leave data readable and recoverable when a tool changes. Use what the project already runs well. Replacing a working service with homegrown machinery can make the system harder to own.

For a new design, start there. For an existing system, compare that route with what actually runs. Look for a service that forwards a call, copies of state that need reconciliation, or a feature whose only job is to repair another layer. **Follow the extra work back to its cause.** Removing a needless cache can also remove an invalidation worker, a retry policy and a stale-data bug.

## Make the decision on evidence

- **Leave it out** when the simpler path meets the need. For a plausible future need, name the event that would change the decision. Skip the unused switch, interface and fallback.
- **Keep it** when it protects a real constraint or makes the whole job easier. A transaction, a mature parser or a managed service can save considerable work. Count setup, coordination, support and recovery, including effort shifted to the customer.
- **Test the difference** when unsure. Pick the case most likely to justify the extra part. Compare both routes on the same inputs and conditions. For a plan, describe the test and which result would change the design. For a review, point to the relevant code or behavior and prioritize the most useful deletion.

## Keep the agent small

Use ordinary code for fixed steps and known branches. Where judgment matters, try one model call with the necessary context. Add a bounded loop when choosing the next action requires fresh judgment about a tool result. Give another agent a job only when separation helps, such as an independent assessment. Keep tools narrow. Enforce permissions, validate outputs and protect consequential actions in code.

When a model changes, replay the hard cases without yesterday's workarounds. Compare the old and reduced workflows on the same model. Retain the checks that catch real failures. Apply this discipline to instructions too. If a prompt keeps growing to explain an awkward tool, fix the tool.

## Finish the simplification

When asked to implement, make the change through the real entry point. Preserve supported callers, existing data and user edits. Test a normal result and the failure that the old machinery might have prevented. Check the artifact or saved state. For a migration, prove recovery before retiring the old route. Remove superseded wiring, configuration and documentation within scope once callers have moved.

Check your own diff. Did an experiment leave behind a dependency, a second source of truth or a workaround for a problem you already solved? Clean up those leftovers.

Show what became easier to run, change or recover, what stayed and why, and any unverified risk. Fewer lines alone prove little. If the current design wins, keep it. Stop when further cuts would make the work harder or less reliable.

See [worked examples](references/worked-examples.md) for choosing infrastructure, stripping back an agent harness and testing a proposed deletion.

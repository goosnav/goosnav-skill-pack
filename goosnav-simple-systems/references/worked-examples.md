# What earns its place?

## Choosing infrastructure for an agent

Start with the job. Each row is an independent choice. A product can need none of these additions.

| Capability | Try first | A reason to go further |
| --- | --- | --- |
| Filesystem | Read the user's existing files in the permitted workspace. | A later session needs durable context. Save a small, inspectable record with the work. |
| Object storage such as S3 | Keep artifacts beside the job where storage is durable. | Other machines need the same large objects, or the worker's disk disappears. Reuse existing shared storage if it fits. |
| Agent loop | Use ordinary code for a known sequence or decision rule. | The next step requires interpreting new evidence. Bound effort, stop on success or no progress, and expose unresolved work. |
| AI gateway | Use the project's approved model access. | Shared policy, quotas or routing need central enforcement. Keep an existing required gateway in the path. |
| Identity | Use the host's existing access controls for a private local tool. | Multiple people need distinct rights. Use established identity and enforce access to each resource. |
| Database | Keep a self-contained document when one writer owns it. | Concurrent changes, uniqueness or related updates need transactions. Try the existing database before adding another. |
| Telephony | Use the channel where the work already happens. | Receiving or placing real calls is part of the product. Use an authorized provider and test with a simulated call first. |

One capability can cover several needs. A shared application may already provide identity, durable records and model access. A local formatter may need only its input and output files. Choose a host for the required runtime, availability, cost and access to data. A new dedicated machine is another system someone must maintain.

## Does a stronger model still need the harness?

A team wants a draft release note with links to the changes. Its workflow sends every change through a planner, a search agent, a writer and a critic. The search index stores a second copy of every change.

Try reading the selected changes directly, asking one model for the draft and checking every cited ID against the selection in code. Keep the source records authoritative. Try a reverted change, two similar titles and a change the reader cannot access. Enforce access before supplying context. Check that the draft reports the right changes and cites the right evidence. Valid links alone cannot establish accuracy.

Compare repeated runs on the same model, cases and quality criteria. Inspect omissions and false claims alongside time, calls and cost. If both paths work equally well, retire the extra stages. If relevant history genuinely exceeds the available context, try an existing search or filtered query. Add retrieval infrastructure only if it improves the failing cases enough to justify indexing, freshness and permissions work. Keep the cases so a future model can challenge that choice again.

## Should a background job become a direct call?

A preview service puts a job on a queue. The page polls for completion. Every edit cancels the previous preview. If a direct render meets the interaction target on the largest supported document, let the page request it directly. Verify that a late response cannot overwrite the latest edit.

Now consider an export promised to finish after the laptop closes. Disconnect immediately after acceptance and restart the worker midway. The finished file must still become available once. Keep durable job state and safe retries. An existing database and worker may already provide both. Replacing the queue with an in-memory callback would make the demo shorter and lose the export.

## Sources

[Alex Noel](https://x.com/alex_no3l/status/2137541743788662833) questions elaborate orchestration as models improve. [Hunter Leath](https://x.com/jhleath/status/2138013992895553802) argues for long-lived interfaces such as files, SQL and APIs. [Kerman Kohli](https://x.com/kermankohli/status/2138096901140721686) challenges reliance on elaborate harnesses and skill files.

The table adapts [John Hwang's list](https://x.com/ainativefirm/status/2138018509812855158). The replies also illustrate why the job matters. [Jay Foss](https://x.com/iamjayfoss/status/2138058128579330506) suggests sharing artifacts as ordinary files. [Daniel](https://x.com/ReadingAdvantag/status/2137718857188114596) describes coordinating work across about ten repositories. For that case, check whether independent release schedules or cross-repository dependencies justify a coordinator before removing one.

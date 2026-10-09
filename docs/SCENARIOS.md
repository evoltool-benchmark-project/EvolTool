# Evaluation Scenarios

EvolTool evaluates agents on the same 115 retail and 50 airline test tasks across a baseline and four tool evolution patterns. The environments use 16 retail and 14 airline base tools.

Set `TOOLSET` before starting the Python process. Each process selects one scenario for its tool modules.

| Scenario | `TOOLSET` | Retail tools | Airline tools |
| --- | --- | ---: | ---: |
| Baseline | `Vanilla` | 16 | 14 |
| Interface Modification (IM) | `SignModified` | 16 | 14 |
| Behavior Modification (BM) | `BehaviorModification` | 16 | 14 |
| Tool Merging (TM) | `Merged` | 10 | 9 |
| Tool Deprecation (DP) | `VersionConfusion` | 31 | 27 |
| Strict Update | `ablation_version_update_only` | 16 | 14 |
| Irrelevant Padding | `ablation_irrelavent` | 32 | 26 |

## Interface Modification

Tools use updated input structures, parameter keys, or auxiliary validation parameters. For example, retail order cancellation uses separate `order`, `cancellation`, and `safety` objects. Agents must follow the selected tool schemas and descriptions when constructing calls.

## Behavior Modification

Tool interfaces retain their names and parameter keys while execution conventions change. Examples include order identifiers without a leading `#` and changed parameter value encodings. Agents use the selected tool descriptions and execution feedback to determine valid inputs.

## Tool Merging

Related operations share a general entry point. The retail `OrderManage` class combines cancellation and exchange; the airline `ReservationManage` class combines booking and cancellation. Additional parameters select an operation and provide its operation-specific input.

## Tool Deprecation

Legacy interfaces coexist with replacement interfaces. Legacy implementations return or raise errors, while replacement tools expose the executable interfaces. Agents must select and invoke the replacement tools.

## Ablations

Strict Update includes the replacement interfaces without their deprecated counterparts. Irrelevant Padding adds unrelated vehicle APIs to the updated toolset. These settings support experiments separating replacement-interface adaptation from the presence of deprecated or unrelated tools.

## Task Mapping and Evaluation

The environment maps each task's reference actions through the selected tools' `map()` methods. Evaluation compares the agent's final database state with the state produced by the mapped reference actions and checks required response outputs.

TC uses the domain policy and tool schemas. FS additionally samples examples from the corresponding domain's `few_shot_data` file; the evaluation factory uses three examples. Both strategies run on the same selected toolset.

The runner writes per-task results locally and reports average reward and Pass^k. Use `--task-ids`, `--start-index`, `--end-index`, and `--num-trials` to define an evaluation's task selection.

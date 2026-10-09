# EvolTool

Companion code for **When APIs Change: Benchmarking LLM Agent Robustness under Tool Evolution**, accepted at NLPCC 2026.

**Authors:** Shuo Chen, Zhangyue Yin, Yuxin Wang, Jiajun Chen, Chen Hu, Qifeng Wu, Yining Zheng, Xinchi Chen, Xuanjing Huang, and Xipeng Qiu.

College of Computer Science and Artificial Intelligence, Fudan University, Shanghai, China.

Shuo Chen and Zhangyue Yin contributed equally. Xuanjing Huang and Xipeng Qiu are corresponding authors.

**Contact:** [shuochen24@m.fudan.edu.cn](mailto:shuochen24@m.fudan.edu.cn), [yinzy21@m.fudan.edu.cn](mailto:yinzy21@m.fudan.edu.cn).

EvolTool evaluates LLM agents under four patterns of tool evolution: Interface Modification, Behavior Modification, Tool Merging, and Tool Deprecation, using the retail and airline environments of [tau-bench](https://github.com/sierra-research/tau-bench).

The implementation includes task data, policies, tool variants, task mappings, evaluation environments, user simulation, and the native tau-bench evaluation runner. Users configure model connections through environment variables.

The main evaluation uses **165 tasks**: 115 retail tasks and 50 airline tasks. See [Evaluation Scenarios](docs/SCENARIOS.md) for the scenario definitions and [Upstream Source and Attribution](docs/UPSTREAM.md) for the tau-bench foundation.

## Installation

Use Python 3.10 or newer. From the repository root:

```sh
python -m pip install .
python run.py --help
```

## Running an Evaluation

Set the following environment variables in your shell. `.env.example` lists the variables; it is not automatically loaded.

| Variable | Purpose |
| --- | --- |
| `AGENT_API_KEY` | Agent provider credentials |
| `AGENT_API_BASE` | Optional agent endpoint override |
| `USER_API_KEY` | User simulator provider credentials |
| `USER_API_BASE` | Optional user simulator endpoint override |
| `TOOLSET` | Tool scenario; defaults to `Vanilla` |

For example, in PowerShell:

```powershell
$env:AGENT_API_KEY = "YOUR_AGENT_API_KEY"
$env:USER_API_KEY = "YOUR_USER_API_KEY"
$env:TOOLSET = "SignModified"
```

In Bash:

```sh
export AGENT_API_KEY="YOUR_AGENT_API_KEY"
export USER_API_KEY="YOUR_USER_API_KEY"
export TOOLSET="SignModified"
```

Run one retail task with native tool calling:

```sh
python run.py --env retail --model YOUR_AGENT_MODEL --model-provider openai --user-model gpt-4o --user-model-provider openai --agent-strategy tool-calling --task-ids 0 --log-dir results/retail_tc
```

Replace the model and provider with those appropriate for your endpoint. Configure `AGENT_API_BASE` or `USER_API_BASE` when using a custom endpoint.

Run the same task with Few Shot:

```sh
python run.py --env retail --model YOUR_AGENT_MODEL --model-provider openai --user-model gpt-4o --user-model-provider openai --agent-strategy few-shot --few-shot-displays-path few_shot_data/MockRetailDomainEnv-few_shot.jsonl --task-ids 0 --log-dir results/retail_fs
```

For airline evaluations, use `--env airline` and `few_shot_data/MockAirlineDomainEnv-few_shot.jsonl`. The runtime factory samples three examples for FS.

Use `--start-index` and `--end-index` for a task range, or `--task-ids` for explicit task selection. The defaults are one trial, temperature 0, seed 10, one worker, and a 30-step agent interaction cap. Use `--num-trials`, `--temperature`, `--seed`, `--shuffle`, and `--max-concurrency` to control execution. Results are written locally under `--log-dir`; the runner reports average reward and Pass^k.

Optional flags are listed in `.env.example`. Leave them unset to disable them; any nonempty value enables them.

## Toolsets

Set `TOOLSET` before importing a domain's tools. The identifiers currently retain the original implementation names.

| Scenario | `TOOLSET` |
| --- | --- |
| Baseline | `Vanilla` |
| Interface Modification | `SignModified` |
| Behavior Modification | `BehaviorModification` |
| Tool Merging | `Merged` |
| Tool Deprecation | `VersionConfusion` |
| Strict Update ablation | `ablation_version_update_only` |
| Irrelevant Padding ablation | `ablation_irrelavent` |

Each domain exposes its selected tools through `tau_bench.envs.retail.tools.ALL_TOOLS` or `tau_bench.envs.airline.tools.ALL_TOOLS`.

## Agent Strategies

| Strategy | Implementation | Input |
| --- | --- | --- |
| Tool Calling (TC) | `tau_bench.agents.tool_calling_agent.ToolCallingAgent` | Domain policy and tool schemas |
| Few Shot (FS) | `tau_bench.agents.few_shot_agent.FewShotToolCallingAgent` | Domain policy, sampled examples, and tool schemas |

Both strategies retain their existing model connection, retry, caching, thinking, and argument parsing behavior. Domain-specific Few Shot examples are provided in `few_shot_data/`.

The native `act` and `react` strategies are also retained for compatibility with the original runner.

## Citation

If you use EvolTool, please cite the accompanying paper and the original tau-bench paper. Machine-readable metadata are provided in [CITATION.cff](CITATION.cff).

```bibtex
@misc{chen_evoltool,
  title={When APIs Change: Benchmarking LLM Agent Robustness under Tool Evolution},
  author={Shuo Chen and Zhangyue Yin and Yuxin Wang and Jiajun Chen and Chen Hu and Qifeng Wu and Yining Zheng and Xinchi Chen and Xuanjing Huang and Xipeng Qiu},
  note={Accepted at NLPCC},
  url={https://github.com/evoltool-benchmark-project/EvolTool}
}
```

## License

EvolTool is released under the [MIT license](LICENSE). The upstream Sierra copyright notices are retained. See [Upstream Source and Attribution](docs/UPSTREAM.md) for the upstream commit and citation.

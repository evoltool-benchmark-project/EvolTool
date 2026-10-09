# Upstream Source and Attribution

EvolTool builds on [tau-bench](https://github.com/sierra-research/tau-bench) by Sierra Research.

The upstream foundation is pinned to commit [`4754e6b406507dbcbce8e8b3855dcf80aaec18ac`](https://github.com/sierra-research/tau-bench/commit/4754e6b406507dbcbce8e8b3855dcf80aaec18ac).

The release retains the `tau_bench` Python package namespace and the upstream retail and airline databases, policies, task definitions, and evaluation architecture. EvolTool adds tool evolution implementations, reference-action mappings, scenario registration, and model connection adaptations.

The upstream MIT license and Sierra copyright notices are retained in [LICENSE](../LICENSE) and the corresponding source files. EvolTool is distributed under the same MIT license.

If you use this benchmark, please cite both the EvolTool paper and the original tau-bench paper. Citation metadata are provided in [CITATION.cff](../CITATION.cff).

```bibtex
@misc{yao2024tau,
  title={tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains},
  author={Shunyu Yao and Noah Shinn and Pedram Razavi and Karthik Narasimhan},
  year={2024},
  eprint={2406.12045},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  url={https://arxiv.org/abs/2406.12045}
}
```

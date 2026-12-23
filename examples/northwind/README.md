# Northwind, chapter 4 of 6: is it allowed?

Northwind Group (fictional bank and insurer) runs eight AI use cases. Six tools look at the same eight, each using
what the others produced, as of 2026-11-30. Synthetic data.

- **Takes:** the same eight use cases, screened against the EU AI Act.
- **Finds:** Contact-centre voice coaching looks prohibited; CV screening and Life underwriting score are high-risk.
- **Gives:** a proposed category, compared with chapter 5.

Try it in the browser: [Is it allowed?](https://flam7791.github.io/ai-act-readiness/)

| Chapter | Question | Repository |
|---|---|---|
| 1 | What do the models cost, and what leaves the building? | [governed-llm-gateway](https://github.com/flam7791/governed-llm-gateway) |
| 2 | Do people use it? | [ai-adoption-tracker](https://github.com/flam7791/ai-adoption-tracker) |
| 3 | Is it worth it? | [ai-value-realisation](https://github.com/flam7791/ai-value-realisation) |
| 4 | Is it allowed? | this one |
| 5 | Is it under control? | [bank-agent-control-tower](https://github.com/flam7791/bank-agent-control-tower) |
| 6 | Do our own rules work? | [policy-controls-lifecycle](https://github.com/flam7791/policy-controls-lifecycle) |

The board reads all six on [one page](https://flam7791.github.io/governed-ai-platform/). These files are
written by [run_case.py](https://github.com/flam7791/governed-ai-platform/blob/main/northwind/run_case.py), and
its CI fails if two tools contradict each other. Do not edit them by hand.

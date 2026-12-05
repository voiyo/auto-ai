# auto-ai

> AI explosion — a lightweight toolkit for wiring AI into everyday automation.

**auto-ai** is a small, dependency-light Python toolkit that helps you chain
LLM calls into simple automation pipelines: summarize, classify, extract, and
act — with plain config instead of heavy frameworks.

## Why

Most automation glue around LLMs ends up as scattered scripts. auto-ai gives
you one tiny, readable core:

- **Pipeline** — chain steps (prompt → transform → act) in a few lines.
- **Adapters** — swap model providers without touching your pipeline logic.
- **CLI** — run any pipeline from the terminal.

## Quick start

```bash
pip install -r requirements.txt
python main.py summarize "Paste any long text here..."
```

## Example

```python
from auto_ai import Pipeline

pipe = Pipeline()
pipe.add_step("summarize", max_words=50)
pipe.add_step("extract_actions")

result = pipe.run(long_text)
print(result)
```

## Roadmap

- [x] Core pipeline engine
- [x] CLI entry point
- [ ] OpenAI / Anthropic adapters
- [ ] Scheduled jobs (cron-style triggers)
- [ ] Webhook input support

## Contributing

Issues and PRs are welcome. Keep it small, keep it readable.

## License

MIT

# Contributing

Thanks for improving the Orbistats developer examples.

## Ground rules
- Prefer complete, runnable examples over empty folders or speculative stubs.
- Never invent Orbistats endpoints, methods, headers, fields, sports coverage, odds markets, event types, rate limits, or SLAs.
- Reference the exact current official contract for every production-facing example.
- Label all fabricated data as synthetic.
- Never submit secrets, customer information, private feeds, or unapproved licensed data.
- Do not call an example an official SDK unless it is packaged, tested, versioned, documented, and maintained as one.

## Development
```bash
python -m pip install -e ".[dev]"
pytest
```

Keep tests deterministic. Use mock transports for unit tests and opt-in controlled environments for integration tests.

# ComplyFlow AI

Evidence mapping and questionnaire review for compliance teams.

## Business problem

Reviewers need to trace control assessments and draft questionnaire answers to specific evidence and spot unsupported assertions.

## Intended users

Security and GRC teams, internal auditors and vendor questionnaire reviewers.

## Implemented capabilities

Document ingestion, chunked evidence retrieval, framework control mapping, questionnaire drafts, privacy scanning, audit exports and a synthetic trust centre.

## System architecture

```mermaid
flowchart LR
    Files[Uploaded or local documents] --> Loader[Document loading and chunking]
    Loader --> Retrieval[Evidence retrieval]
    Retrieval --> Agent[Control mapping and questionnaire review]
    Provider[Optional model provider] --> Agent
    Agent --> Report[Markdown and audit ZIP]
    Agent --> Store[(SQLite review history)]
```

## Technology stack

Python, Streamlit, FastAPI, pandas, SQLite, TF-IDF retrieval and optional model providers.

## Repository structure

`src/` holds ingestion, retrieval, agent and reporting modules. `app.py` is the workspace, `api_server.py` provides an API, and `examples/` contains a synthetic scenario.

## Quick start

From a fresh clone, activate a Python virtual environment before installing dependencies. The terminal examples below use separate shell commands from the same start directory unless the snippet changes directory.

```bash
python -m pip install -r requirements.txt pytest
streamlit run app.py --server.address 127.0.0.1
```

## Reproducible demonstration

Run from the project directory containing the installed source. For the repositories with a nested app, follow the working directory shown in the command.

```bash
python -m examples.demo
```

### Example input and output

The synthetic access policy is mapped against SOC 2 Readiness controls. Output shows matching control and source chunk identifiers, then the audit ZIP member names. Review coverage and missing evidence in context.

## Testing

Install pytest if your project requirements did not already install it.

```bash
python -m pytest -q
```

## Security and privacy

The scanner uses pattern matching. Treat it as an aid to manual redaction. Internal reports may contain original evidence excerpts. The trust centre serves fixed fictional text and has no connection to uploaded files. External provider modes may transmit evidence snippets.

## Deployment boundaries

Use synthetic data and local binding for demonstrations. Review container port mappings and configure authenticated access, retention and egress controls before considering shared use.

## Known limitations

Framework mappings are engineering aids. Formal certification and compliance determinations require independent assessment. Model citations still require judgement about whether a quote supports an assertion.

## Roadmap

Add page-level ingestion fixtures, export review policies and stronger separation of users and workspaces.

## License

[MIT](LICENSE).

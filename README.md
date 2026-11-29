# prism-testbed

A small Flask notes app used as the benchmark repository for PRism (CMPSC 320).
Its pull requests contain deliberately seeded defects. Do not merge them.

```
pip install -r requirements.txt
pytest
flask --app app run
```

## Endpoints

- `GET /search?q=` full-text search
- `GET /search/tags?tag=` notes with a tag

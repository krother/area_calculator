uv run ruff check .
uv run ruff format .
uv run ty check .
uv run pytest -m "not integration"

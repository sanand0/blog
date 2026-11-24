build:
  bash setup.sh
talks:
  uv run scripts/talks.py
update:
  #!/usr/bin/env bash
  set -euo pipefail

  mapfile -t markdown < <(find posts pages -name '*.md' -print | sort)
  uv run ~/code/scripts/summarize.py blog "${markdown[@]}" --provider chatgpt --workers 8
  uv run scripts/tag_proposals.py recount

  just build
  just test
test:
  uv run --with pytest --with pyyaml --with typer --with numpy --with ruamel.yaml --with scikit-learn --with duckdb --with rich --with tenacity --with python-dotenv pytest -q scripts
tags-recount:
  uv run scripts/tag_proposals.py recount
tags-review:
  uv run scripts/tag_proposals.py evaluate
tags-promote tag description:
  uv run scripts/tag_proposals.py promote "{{tag}}" --description "{{description}}"
til:
  uv run scripts/til.py
questions:
  uv run scripts/questions.py
mistakes:
  uv run scripts/mistakes.py
linkedin:
  uv run scripts/linkedin_blog_map.py
embeddings:
  # Optional analytical artifact. This deliberately re-embeds invalid legacy vectors.
  uv run analysis/embeddings/embeddings.py
  uv run analysis/embeddings/blogmap.py
  cp -R analysis/embeddings/blogmap ~/r2/files/blog/
serve:
  cd public && uv run python -m http.server 8000

# Codebase Genius — Tree-sitter + LLM Upgraded Edition

This version adds optional Tree-sitter parsing and optional LLM (OpenAI) summarization to the upgraded starter.
It's designed to be robust: everything works without Tree-sitter or an LLM key, but if you provide them you'll get
richer parsing and human-quality prose.

## Quick start (recommended)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Using the CLI
Basic (no LLM, AST-based parsing):
```bash
python run.py https://github.com/pallets/flask
```

With tree-sitter (if configured) and LLM (requires OPENAI_API_KEY in env):
```bash
export OPENAI_API_KEY="sk-..."
python run.py https://github.com/pallets/flask --use-tree --use-llm
```

Output is written to `/tmp/outputs/<repo_name>/docs.md`

## Notes on Tree-sitter
- Installing tree-sitter and building language libraries can be nontrivial on some platforms.
- If you want full tree-sitter support, follow the tree-sitter-python README and build a shared library,
  then adapt `BE/utils.py` to point to the built `.so` file.

## Notes on LLM usage
- This code uses `openai` package and expects `OPENAI_API_KEY` environment variable.
- The LLM features are optional and gracefully degrade if the key or package is missing.

## Next steps
- Add more precise inter-file call resolution (use static analysis or runtime traces).
- Add Streamlit frontend to upload or paste repo URLs and view docs inside the app.

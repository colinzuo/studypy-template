# studypy

## install

### install uv

[https://docs.astral.sh/uv/pip/](https://docs.astral.sh/uv/pip/)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh

uv python install 3.10 3.11 3.12

# uv pip compile pyproject.toml -o requirements.txt
# uv pip compile pyproject.toml --extra foo -o requirements.txt
# uv pip compile pyproject.toml --all-extras -o requirements.txt
```

### create venv and install

```shell
uv venv --python 3.12

source .venv/bin/activate

uv pip install -r requirements.txt

uv pip install -e .
```

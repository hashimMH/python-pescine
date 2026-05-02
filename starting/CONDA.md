# Conda environment — how to use it

This project uses a Miniconda environment named **`starting`** that pins
**Python 3.10** (as required by the 42 piscine rules) and includes
**flake8** for the norm check.

## Where things live

| What                       | Path                                                                  |
|----------------------------|-----------------------------------------------------------------------|
| Miniconda base install     | `/opt/homebrew/Caskroom/miniconda/base/`                              |
| All envs root              | `/opt/homebrew/Caskroom/miniconda/base/envs/`                         |
| **The `starting` env**     | `/opt/homebrew/Caskroom/miniconda/base/envs/starting/`                |
| Python 3.10 binary         | `/opt/homebrew/Caskroom/miniconda/base/envs/starting/bin/python`      |
| flake8 binary              | `/opt/homebrew/Caskroom/miniconda/base/envs/starting/bin/flake8`      |
| Site-packages              | `…/envs/starting/lib/python3.10/site-packages/`                       |

Verify:

```bash
conda env list
```

The active env is marked with `*`.

## Daily workflow

### Activate the env (once per terminal session)

```bash
conda activate starting
```

Your prompt switches to `(starting) …`. Inside this env:

- `python` and `python3` both point to the env's **Python 3.10**.
- `pip install <pkg>` installs into this env only — not your system.
- `flake8` is available for norm checks.

### Run an exercise

```bash
cd /Users/hashim/42_projects/python/starting
python ex04/whatis.py 14
python ex05/building.py "Hello World!"
```

### Lint with flake8 (the norm check)

```bash
flake8 ex05/building.py
# or run on a whole module
flake8 ex05
# nothing printed = clean
```

### Leave the env

```bash
conda deactivate
```

## Maintenance

### List all envs

```bash
conda env list
```

### Install a new package into the env

```bash
conda activate starting
pip install <package>           # via pip (works for everything on PyPI)
# or
conda install <package>         # via conda channels
```

### Remove the env (clean slate)

```bash
conda env remove -n starting
```

### Re-create the env from scratch

```bash
conda create -n starting -y python=3.10 flake8
```

## Optional: auto-activate inside this project folder

If you don't want to type `conda activate starting` every time, append this
to `~/.zshrc`. It activates the env automatically whenever you `cd` into
the project, and deactivates when you leave.

```bash
chpwd_functions+=("_pyepiscine_autoenv")
_pyepiscine_autoenv() {
  if [[ "$PWD" == /Users/hashim/42_projects/python/starting* ]]; then
    [[ "$CONDA_DEFAULT_ENV" != "starting" ]] && conda activate starting
  elif [[ -n "$CONDA_DEFAULT_ENV" && "$CONDA_DEFAULT_ENV" == "starting" ]]; then
    conda deactivate
  fi
}
```

After saving, reload the shell:

```bash
source ~/.zshrc
```

## Notes

- **Why an env at all?** The piscine rules require Python 3.10 specifically.
  Your system Python (via pyenv) is 3.11, which would technically violate
  the rule. The conda env keeps a clean 3.10 just for this work, isolated
  from the rest of your system.
- **`python` vs `python3` inside the env.** Both point to Python 3.10 once
  the env is active. The 42 subjects use `python …`; that works here.
  Outside the env, `python3` falls back to your system pyenv 3.11 — which
  is why you should always check the prompt shows `(starting)` before
  running an exercise.
- **You don't need `pip install --user`** inside a conda env — packages
  install into the env automatically and stay isolated.

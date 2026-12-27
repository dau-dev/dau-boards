# Develop and contribute

Contributions are welcome under the
[Apache 2.0 license](https://github.com/dau-dev/dau-boards/blob/main/LICENSE).
Every commit needs a Developer Certificate of Origin sign-off
(`git commit -s`).

## Set up

```bash
git clone https://github.com/dau-dev/dau-boards.git
cd dau-boards
make develop
```

`make develop` installs the package in editable mode with its development
dependencies. `make` with no arguments lists the targets. Nothing in this
repository needs a vendor tool or a board.

## Lint, type-check, test

```bash
make lint       # ruff, mdformat and codespell
make checks     # distribution check and ty
make coverage   # the test suite, with coverage
```

The tests resolve every packaged board through dau-build and check the
README example and the boards reference against the options.

On pull requests and on `main`, CI installs `dau-build` from its `main`
branch, so a board here can use a platform field that has merged in
dau-build but has not been released. Tagged builds use the released
version.

## Documentation

The pages under `docs/src` and the README make up the documentation site. It
is built with [yardang](https://github.com/python-project-templates/yardang)
from `[tool.yardang]` in `pyproject.toml`, which lists the pages in order, and
the docs workflow publishes it to GitHub Pages after each green build on
`main`. To build it locally:

```bash
uv pip install "yardang[themes]"
yardang build
```

The site is written to `docs/html`.

## Pull requests

Open a pull request against `main`. A draft is fine while the change is in
progress. Squash into logical commits, all signed, and open an issue first
for anything larger than a new board or a fix.

# Installation

TOON - Token-Oriented Object Notation requires Python 3.13 or later.

## Install from PyPI

The easiest way to install toonlib is from PyPI:

```bash
pip install toonlib
```

## Install from Source

You can also install from source:

```bash
git clone https://github.com/JnyJny/toonlib.git
cd toonlib
pip install -e .
```

## Development Installation

For development, we recommend using `uv`:

```bash
git clone https://github.com/JnyJny/toonlib.git
cd toonlib
uv sync
```

This will install all dependencies including development tools.

## Verify Installation

After installation, verify that toonlib is working:

```bash
tq --version
```

You should see the version number displayed.

## Next Steps

Now that you have toonlib installed, check out the [Quick Start](quickstart.md) guide to learn how to use it.
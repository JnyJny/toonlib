# CLI Usage

TOON - Token-Oriented Object Notation provides a command-line interface built with Typer.

## Basic Syntax

```bash
tq [OPTIONS] [COMMAND] [ARGS]...
```

## Global Options

The following options are available for all commands:

- `--help`: Show help message and exit
- `--version`: Show version and exit

## Commands

### Help

Get help for the CLI or any specific command:

```bash
tq --help
tq [command] --help
```

### Version

Display the version:

```bash
tq --version
```

## Self-Subcommands

TOON - Token-Oriented Object Notation uses a self-subcommand pattern, where the main command can also act as a subcommand. This provides a clean and intuitive interface.

## Logging

The CLI uses structured logging with Loguru. You can control the log level using:

```bash
tq --log-level DEBUG [command]
```

## Examples

For specific usage examples, see the [Examples](examples.md) page.

## Error Handling

The CLI provides clear error messages and appropriate exit codes:

- `0`: Success
- `1`: General error
- `2`: Command line usage error

## Shell Completion

TOON - Token-Oriented Object Notation supports shell completion for bash, zsh, and fish. To enable it:

### Bash

```bash
eval "$(_TQ_COMPLETE=bash_source tq)"
```

### Zsh

```bash
eval "$(_TQ_COMPLETE=zsh_source tq)"
```

### Fish

```bash
eval "$(_TQ_COMPLETE=fish_source tq)"
```
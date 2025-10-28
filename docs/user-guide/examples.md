# Examples

This page provides practical examples of using TOON - Token-Oriented Object Notation.

## Basic Usage

### Getting Help

```bash
# Show main help
tq --help

# Show help for a specific command
tq [command] --help
```

### Check Version

```bash
tq --version
```

## Advanced Usage

### Using with Different Log Levels

```bash
# Run with debug logging
tq --log-level DEBUG [command]

# Run with minimal logging
tq --log-level ERROR [command]
```

### Using with Configuration

```bash
# Set configuration via environment variables
export TOONLIB_SETTING_NAME=value
tq [command]

# Or create a .env file
echo "TOONLIB_SETTING_NAME=value" > .env
tq [command]
```
## Common Workflows

### Example Workflow 1

```bash
# Step 1: Initialize
tq init

# Step 2: Process
tq process --input file.txt

# Step 3: Output
tq output --format json
```

### Example Workflow 2

```bash
# One-liner example
tq process --input file.txt --output result.txt --verbose
```

## Error Handling Examples

### Common Errors

```bash
# File not found
tq process --input nonexistent.txt
# Error: Input file 'nonexistent.txt' not found

# Invalid option
tq --invalid-option
# Error: No such option: --invalid-option
```

### Debugging

```bash
# Run with debug logging to troubleshoot
tq --log-level DEBUG process --input file.txt
```

## Integration Examples

### Use in Scripts

```bash
#!/bin/bash
set -e

# Check if toonlib is installed
if ! command -v tq &> /dev/null; then
    echo "toonlib is not installed"
    exit 1
fi

# Run the command
tq process --input "$1" --output "$2"
echo "Processing complete"
```

### Use with Make

```makefile
.PHONY: process
process:
	tq process --input input.txt --output output.txt

.PHONY: clean
clean:
	rm -f output.txt toonlib.log
```

## Performance Tips

- Use appropriate log levels in production
- Process files in batches when possible
- Use configuration files for repeated settings

## Next Steps

- Learn more about the [API Reference](../reference/)
- Check out the [Contributing Guide](../contributing.md)
- Visit the [GitHub repository](https://github.com/JnyJny/toonlib)
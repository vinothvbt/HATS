# Copilot Instructions for HATS (Hacking Automation Tool Suite)

## Project Overview
- **HATS** is a Python framework for automating cybersecurity tools with a simple, Flask-like API (e.g., `hats.nmap(...)`).
- The architecture is modular: tools are grouped by category (recon, exploit, post_exploit, report, etc.), and new tools are defined via YAML configs.
- Security is foundational: all tool execution is sandboxed and arguments are sanitized to prevent command injection.

## Key Components
- `hats/core.py`: Main engine (`HATSEngine`) for tool execution, async support, output parsing, and workflow automation.
- `hats/security.py`: ArgumentSanitizer and SecurityContext for input validation and safe command construction.
- `hats/dynamic_interface.py`: Dynamically generates user-facing API (e.g., `hats.nmap()`, `hats.report()`) from YAML config.
- `hats/config_loader.py`: Loads tool definitions and categories from YAML files in `configs/`.
- `categories/`: Contains category modules (e.g., recon, exploit) for logical grouping.
- `examples/`, `tests/`: Example usage and test scripts.
- `therealhat.py`: Comprehensive demonstration of the API, workflows, and security features.

## Developer Workflows
- **Install**: `pip install -r requirements.txt` then `python setup.py install` or `pip install -e .`
- **Run Example**: `python therealhat.py` (shows all major API features and security checks)
- **Add Tool**: Define in `configs/tools.yaml`, implement parser in `core.py` if needed, and it becomes available as `hats.<tool>()`.
- **Testing**: Place tests in `tests/` and run with `pytest` or similar.
- **Debugging**: Logs are output via the built-in logger; check for `[hats.core]`, `[hats.security]`, etc. in console output.

## Project-Specific Patterns
- **Dynamic API**: All tool functions are generated at runtime from YAML, not hardcoded. Use `hats.<tool>()` or `HATS().<tool>()`.
- **Argument Detection**: Arguments are auto-classified (IP, port, range, file, etc.) using regex and type checks.
- **Security**: Never bypass `ArgumentSanitizer` or `SecurityContext` when adding new execution paths.
- **Output Parsing**: Each tool can have a custom parser in `core.py` (see `_parse_nmap`, `_parse_masscan`, etc.).
- **Async Support**: Use `HATSEngine.execute_tool_async` for non-blocking execution; see `async_scanning_example` in `therealhat.py`.
- **Workflows**: Use `engine.execute_workflow([...])` or `hats.workflow([...])` for multi-step automation.

## Integration Points
- **External Tools**: Tools must be installed on the system and defined in `configs/tools.yaml`.
- **YAML Configs**: All tool metadata, argument patterns, and categories are managed via YAML for extensibility.
- **Sandboxing**: All subprocesses run in `/tmp` with a restricted environment for safety.

## Examples
- See `therealhat.py` for end-to-end usage, including async, batch, and security demonstrations.
- Example: `hats.nmap('127.0.0.1', range(1, 100), mode='fast')` auto-detects argument types and returns parsed results.

## Conventions
- Always update YAML configs and add a parser if introducing a new tool.
- Prefer the dynamic API (`hats.<tool>()`) over direct subprocess calls.
- Use docstrings and logging for all new modules and major functions.

---

For more, see `README.md` and `therealhat.py`. If anything is unclear or missing, please provide feedback to improve these instructions.

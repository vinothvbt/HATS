# HATS Plugin System

- Drop Python files in this directory to extend HATS with new tools or output parsers.
- Each plugin must define a `register(engine)` function.
- Use `engine.register_tool(...)` to add tools at runtime.

## Example
```python
def register(engine):
    def my_parser(output):
        return {'result': output.strip()}
    engine.register_tool(
        name="mytool",
        command=["echo", "Hello from plugin!"],
        category="custom",
        argument_patterns=[],
        parser=my_parser
    )
```

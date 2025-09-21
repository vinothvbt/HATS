"""
Sample HATS Plugin
This demonstrates how to add a custom tool and parser via the plugin system.
"""

def register(engine):
    # Register a new tool (dummy example)
    engine.register_tool(
        name="customscan",
        command=["echo", "Custom scan executed!"],
        category="recon",
        argument_patterns=[{"type": "ip", "pattern": r"\\b(?:[0-9]{1,3}\\.){3}[0-9]{1,3}\\b"}],
        parser=customscan_parser
    )

def customscan_parser(output):
    return {"custom_output": output.strip()}

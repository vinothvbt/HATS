# HATS Framework PyPI Deployment

## Overview
This directory contains the HATS Framework ready for PyPI deployment.

## Version
- **Current Version**: 2.1.0
- **Status**: Production/Stable
- **Security Audit**: Passed (Enterprise Grade)

## Installation
```bash
pip install hats-framework
```

## Quick Start
```python
from hats import nmap, gobuster, nikto
result = nmap("target.com")
```

## Features
- 36 Professional Security Tools
- Enterprise Security Hardening
- OPSEC Compliance
- Dynamic Tool Interface
- Comprehensive Logging
- Zero GUI Dependencies

## Build Commands
```bash
# Install build tools
pip install build twine

# Build package
python -m build

# Upload to Test PyPI
twine upload --repository testpypi dist/*

# Upload to PyPI  
twine upload dist/*
```

## Package Structure
```
hats-framework/
├── hats/                 # Main package
├── configs/              # Tool configurations
├── examples/             # Usage examples
├── tests/                # Test suite
├── setup.py              # Package setup
├── pyproject.toml        # Build config
├── README.md             # Documentation
└── requirements.txt      # Dependencies
```

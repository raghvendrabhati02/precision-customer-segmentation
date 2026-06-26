# Contributing to PrecisionCustomer

Thank you for your interest in contributing to **PrecisionCustomer**! We welcome improvements, bug fixes, and feature additions.

---

## 🚀 Branching Strategy

- **main**: Protected branch representing the stable release. All commits must be merged via pull requests.
- **feature/your-feature-name**: Use this naming pattern for adding new features or components.
- **bugfix/your-fix-name**: Use this naming pattern for patching bugs.

---

## 🎨 Code Style and Formatting

We maintain production quality. Please ensure your additions respect the following rules:

1. **Python Version**: Must run successfully on Python 3.11+.
2. **Formatting**: Format python scripts using `black`.
3. **Linting**: Lint scripts with `flake8` or `ruff`.
4. **Type Hints**: All functions should specify type annotations.
5. **Docstrings**: Provide standard Google-style docstrings for modules and public methods.

---

## 🧪 Testing

Before creating a pull request, run pytest to ensure all unit and integration tests pass:
```bash
pytest
```
Ensure your contributions include corresponding unit tests under the `tests/` directory.

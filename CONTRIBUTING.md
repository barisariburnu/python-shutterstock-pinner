# Contributing to Shutterstock Pinner

Thank you for your interest in contributing to Shutterstock Pinner! We welcome contributions from the community.

## Getting Started

### Prerequisites

- Python 3.7 or higher
- Git
- A GitHub account

### Setting Up Development Environment

1. Fork the repository on GitHub
2. Clone your fork locally:

```bash
git clone https://github.com/barisariburnu/python-shutterstock-pinner.git
cd python-shutterstock-pinner
```

3. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a copy of `.env.example` as `.env` and fill in your credentials:

```bash
cp .env.example .env
```

## Running Tests

We use pytest for testing. To run the test suite:

```bash
pytest tests/ -v
```

To run a specific test file:

```bash
pytest tests/test_main.py -v
```

To run a specific test:

```bash
pytest tests/test_main.py::TestMain::test_parse_image_url -v
```

## Code Style

We follow PEP 8 style guidelines. Please ensure your code adheres to these standards.

### Linting

You can check your code with:

```bash
flake8 .
```

Or with pylint:

```bash
pylint **/*.py
```

## Making Changes

### Branch Naming

- `feature/` - New features
- `bugfix/` - Bug fixes
- `hotfix/` - Urgent fixes
- `docs/` - Documentation changes

Example: `feature/add-new-platform`

### Commit Messages

We follow conventional commit format:

- `feat: add new feature`
- `fix: fix bug in feature`
- `docs: update documentation`
- `test: add tests`
- `refactor: refactor code`

### Pull Request Process

1. Update the documentation if needed
2. Add tests for new features or bug fixes
3. Ensure all tests pass
4. Update the README if you've changed the usage
5. Submit a pull request with a clear description of your changes

## Adding Tests

We aim for high test coverage. When adding new features:

1. Write unit tests for new functions
2. Mock external dependencies (API calls, database operations)
3. Test both success and failure cases
4. Run tests before submitting your PR

## Documentation

- Keep README.md updated with new features
- Add docstrings to functions and classes
- Comment complex logic
- Update CHANGELOG.md (if present) with version changes

## Reporting Issues

When reporting issues, please include:

- Python version
- Operating system
- Steps to reproduce
- Expected behavior
- Actual behavior
- Error messages or logs

## Code Review

All pull requests require code review before merging. Please:

- Respond to review comments promptly
- Make requested changes or provide justification
- Keep discussions focused and constructive

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

Feel free to open an issue for questions or discussion.

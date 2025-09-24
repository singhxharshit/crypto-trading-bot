# Contributing to Binance Futures Trading Bot

Thank you for your interest in contributing to this project! We welcome contributions from the community.

## 🤝 How to Contribute

### 🐛 Reporting Bugs

1. **Check existing issues** first to avoid duplicates
2. **Use the bug report template** when creating new issues
3. **Include detailed information**:
   - Python version
   - Operating system
   - Error messages and logs
   - Steps to reproduce

### ✨ Suggesting Features

1. **Check if the feature already exists** or is planned
2. **Open a feature request** with detailed description
3. **Explain the use case** and benefits
4. **Consider implementation complexity**

### 🔧 Code Contributions

#### Prerequisites
- Python 3.7+
- Git knowledge
- Understanding of cryptocurrency trading concepts
- Binance API familiarity

#### Development Setup

1. **Fork the repository**
```bash
git clone https://github.com/yourusername/binance-futures-trading-bot.git
cd binance-futures-trading-bot
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run tests to verify setup**
```bash
python test_bot.py
```

#### Making Changes

1. **Create a feature branch**
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes**
   - Follow existing code style
   - Add type hints
   - Include docstrings
   - Update tests

3. **Test your changes**
```bash
python test_bot.py
python verify_bot.py
```

4. **Commit with clear messages**
```bash
git commit -m "Add: New feature description"
```

5. **Push and create pull request**
```bash
git push origin feature/your-feature-name
```

## 📝 Code Style Guidelines

### Python Style
- Follow PEP 8 guidelines
- Use type hints for all functions
- Include comprehensive docstrings
- Maximum line length: 100 characters

### Example Code Style
```python
def place_order(self, symbol: str, side: str, quantity: float) -> Dict:
    """
    Place a trading order
    
    Args:
        symbol: Trading pair (e.g., 'BTCUSDT')
        side: Order side ('BUY' or 'SELL')
        quantity: Order quantity
        
    Returns:
        Order response dictionary
        
    Raises:
        BinanceAPIException: If API call fails
    """
    # Implementation here
```

### Commit Message Format
```
Type: Brief description

Detailed explanation if needed

- List specific changes
- Include any breaking changes
- Reference issues: Fixes #123
```

**Types:**
- `Add:` New features
- `Fix:` Bug fixes
- `Update:` Improvements to existing features
- `Docs:` Documentation changes
- `Test:` Adding or updating tests
- `Refactor:` Code restructuring without functionality changes

## 🧪 Testing Requirements

### Before Submitting
- [ ] All existing tests pass
- [ ] New tests added for new functionality
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] No linter errors

### Test Coverage
- Unit tests for new functions
- Integration tests for trading features
- Mock tests for API interactions
- Error handling tests

## 📚 Documentation

### Required Documentation
- Function docstrings with type hints
- README updates for new features
- Code comments for complex logic
- Example usage in `examples.py`

### Documentation Style
- Clear, concise explanations
- Include code examples
- Specify prerequisites
- Note any limitations

## 🚀 Release Process

### Version Numbering
- Follow semantic versioning (SemVer)
- Major.Minor.Patch format
- Breaking changes increment major version

### Release Checklist
- [ ] All tests passing
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] Version bumped in relevant files
- [ ] Git tag created

## 🛡️ Security Guidelines

### API Security
- Never commit API keys or secrets
- Use environment variables for sensitive data
- Validate all user inputs
- Implement proper error handling

### Code Security
- No hardcoded credentials
- Secure logging practices
- Input sanitization
- Error message safety

## 📋 Issue Templates

### Bug Report Template
```markdown
**Bug Description**
Clear description of the bug

**Steps to Reproduce**
1. Step one
2. Step two
3. Step three

**Expected Behavior**
What should happen

**Actual Behavior**
What actually happens

**Environment**
- OS: [Windows/macOS/Linux]
- Python version: [3.x.x]
- Bot version: [x.x.x]

**Logs**
Include relevant log entries
```

### Feature Request Template
```markdown
**Feature Description**
Clear description of the proposed feature

**Use Case**
Why this feature would be valuable

**Proposed Implementation**
Ideas for how it could be implemented

**Additional Context**
Any other relevant information
```

## 💬 Community Guidelines

### Be Respectful
- Use welcoming and inclusive language
- Respect different viewpoints and experiences
- Focus on constructive feedback
- Help newcomers get started

### Communication Channels
- GitHub Issues for bugs and features
- Pull Requests for code contributions
- Discussions for general questions

## 🏆 Recognition

Contributors will be recognized in:
- README.md contributors section
- CHANGELOG.md for their contributions
- Release notes for significant contributions

## ❓ Questions?

If you have questions about contributing:
1. Check existing documentation
2. Search through issues
3. Create a new issue with the question label

Thank you for contributing to make this project better! 🚀
# Unit Testing and pytest: A Comprehensive Guide

# What is Unit Testing?
# Unit testing is a software testing method where individual components (units) of a software are tested in isolation to verify they work as expected. A "unit" is typically the smallest testable part of an application - often a single function or method.

# Key Characteristics:
1. Tests small, isolated pieces of code
2. Fast to execute
3. Helps catch bugs early
4. Provides documentation of expected behavior
5. Enables safe refactoring

# What is pytest?
# pytest is a popular Python testing framework that makes it easy to write small, readable tests while scaling to support complex functional testing.

# Advantages of pytest:
1. Simple syntax (no need for TestCase classes)
2. Powerful fixture system for test dependencies
3. Rich plugin architecture
4. Detailed failure reports
5. Supports parallel test execution

# Why Do We Use Unit Testing and pytest?
1. Early Bug Detection: Catch issues during development
2. Code Quality: Encourages modular, testable design
3. Documentation: Tests serve as living documentation
4. Refactoring Safety: Ensures changes don't break existing functionality
5. Regression Prevention: Catch bugs that reappear
6. CI/CD Integration: Automated testing in deployment pipelines

# Where We Use Unit Testing
1. Backend Development: Testing API endpoints, business logic
2. Data Processing: Verifying data transformations
3. Scientific Computing: Ensuring mathematical correctness
4. Machine Learning: Testing model components
5. DevOps Scripts: Verifying automation scripts
6. Any Python Project: From small scripts to large applications

# Example with pytest
# Let's say we have a simple calculator module (calculator.py):

``` python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
```

# Here's how we'd test it with pytest (test_calculator.py):

```python
import pytest
from calculator import add, subtract, multiply, divide

# Test basic operations
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(10, -2) == 12

def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10
    assert multiply(0, 100) == 0

def test_divide():
    assert divide(10, 2) == 5
    assert divide(9, 3) == 3

# Test exception handling
def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)

# Parameterized tests (multiple inputs for same test)
@pytest.mark.parametrize("a,b,expected", [
    (1, 1, 2),
    (2, 3, 5),
    (100, 200, 300),
])
def test_add_parametrized(a, b, expected):
    assert add(a, b) == expected
```
# Running the Tests
# Run tests from command line:

``` bash
pytest test_calculator.py -v
Sample output:

text
============================= test session starts ==============================
collected 7 items

test_calculator.py::test_add PASSED                                      [ 14%]
test_calculator.py::test_subtract PASSED                                 [ 28%]
test_calculator.py::test_multiply PASSED                                 [ 42%]
test_calculator.py::test_divide PASSED                                   [ 57%]
test_calculator.py::test_divide_by_zero PASSED                           [ 71%]
test_calculator.py::test_add_parametrized[1-1-2] PASSED                  [ 85%]
test_calculator.py::test_add_parametrized[2-3-5] PASSED                  [100%]

============================== 7 passed in 0.02s ==============================
```
# Advanced pytest Features
1. Fixtures: For setup/teardown and dependency injection
2. Markers: To categorize tests (e.g., @pytest.mark.slow)
3. Mocking: Using pytest-mock to mock external dependencies
4. Plugins: Hundreds of plugins for special needs
5. Parallel Execution: Run tests in parallel with pytest-xdist

# Unit testing with pytest provides a robust foundation for building reliable, maintainable software while keeping the test code clean and expressive.
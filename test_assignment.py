import pytest
import ast
import importlib
from unittest.mock import patch

# Test to check for docstring
def test_docstring():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    docstring = ast.get_docstring(tree)
    assert docstring is not None, "DMACC Student, there does not appear to be a docstring at the top of your code. Please add a docstring explaining what your code does."

# Test to check for the function 'hourly_employee_input'
def test_hourly_employee_input_function():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    function_def = any(isinstance(node, ast.FunctionDef) and node.name == 'hourly_employee_input' for node in ast.walk(tree))
    assert function_def, "DMACC Student, there does not appear to be a function named 'hourly_employee_input' in your code. Please create a function named 'hourly_employee_input'."

# Test to check for the function 'weekly_pay'
def test_weekly_pay_function():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    function_def = any(isinstance(node, ast.FunctionDef) and node.name == 'weekly_pay' for node in ast.walk(tree))
    assert function_def, "DMACC Student, there does not appear to be a function named 'weekly_pay' in your code. Please create a function named 'weekly_pay'."

# Helper function to check if a function contains a specific variable
def function_contains_variable(function_name, variable_name):
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            for sub_node in ast.walk(node):
                if isinstance(sub_node, ast.Assign):
                    for target in sub_node.targets:
                        if isinstance(target, ast.Name) and target.id == variable_name:
                            return True
    return False

# Test to check if 'hourly_employee_input' function contains a variable named 'name'
def test_hourly_employee_input_contains_name():
    assert function_contains_variable('hourly_employee_input', 'name'), "DMACC Student, the function 'hourly_employee_input' does not contain a variable named 'name'. Please add a variable named 'name' to the function."

# Test to check if 'hourly_employee_input' function contains a variable named 'hours_worked'
def test_hourly_employee_input_contains_hours_worked():
    assert function_contains_variable('hourly_employee_input', 'hours_worked'), "DMACC Student, the function 'hourly_employee_input' does not contain a variable named 'hours_worked'. Please add a variable named 'hours_worked' to the function."

# Test to check if 'hourly_employee_input' function contains a variable named 'hourly_pay_rate'
def test_hourly_employee_input_contains_hourly_pay_rate():
    assert function_contains_variable('hourly_employee_input', 'hourly_pay_rate'), "DMACC Student, the function 'hourly_employee_input' does not contain a variable named 'hourly_pay_rate'. Please add a variable named 'hourly_pay_rate' to the function."

def test_hourly_employee_input_contains_weekly_paid_amount():
    assert function_contains_variable('hourly_employee_input', 'weekly_paid_amount'), "DMACC Student, the function 'hourly_employee_input' does not contain a variable named 'weekly_paid_amount'. Please add a variable named 'weekly_paid_amount' to the function."


# Test to check the return value of 'weekly_pay' function
def test_weekly_pay_return_value():
    from assignment import weekly_pay
    assert weekly_pay(38, 22.63) == 38 * 22.63, "DMACC Student, the function 'weekly_pay' did not return the expected value for inputs (38, 22.63)."
    assert weekly_pay(40, 15.00) == 40 * 15.00, "DMACC Student, the function 'weekly_pay' did not return the expected value for inputs (40, 15.00)."
    assert weekly_pay(20, 10.50) == 20 * 10.50, "DMACC Student, the function 'weekly_pay' did not return the expected value for inputs (20, 10.50)."

# Helper function to run the assignment.py script with mocked input
def run_function_with_input(inputs):
    with patch('builtins.input', side_effect=inputs):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment)  # Note to grader: This helps it re-execute
            assignment.hourly_employee_input()
            return mock_print

# Test to check the output of 'hourly_employee_input' function
def test_hourly_employee_input_output():
    inputs = ["John", 38, 22.63]
    expected_output = "Name: John; Hours worked this week: 38; Weekly Pay: $859.94"
    mock_print = run_function_with_input(inputs)
    try:
        mock_print.assert_called_with(expected_output)
    except AssertionError as e:
        actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
        raise AssertionError(
            f'Tested using inputs: ["John", 38, 22.63]\n'
            f"Expected print output: '{expected_output}'\n"
            f"Actual print output: '{actual_output}'\n"
            "DMACC Student, your code did not produce the expected output for the input flow {inputs}. Please check your logic and ensure it handles the input correctly."
        ) from e

# Test to check the formatting of the float conversion
def test_hourly_employee_input_float_formatting():
    inputs = ["Smith", 39, 20]
    expected_output = "Name: Smith; Hours worked this week: 39; Weekly Pay: $780.00"
    mock_print = run_function_with_input(inputs)
    try:
        mock_print.assert_called_with(expected_output)
    except AssertionError as e:
        actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
        raise AssertionError(
            f'Tested using inputs: ["Smith", 39, 20]\n'
            f"Expected print output: '{expected_output}'\n"
            f"Actual print output: '{actual_output}'\n"
            "DMACC Student, your code did not produce the expected output for the input flow {inputs}. Please check your logic and ensure it handles the input correctly.\n"
            "Please verify you are rounding to 2 decimal places for your output."
        ) from e
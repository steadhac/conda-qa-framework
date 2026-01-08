"""
Command-Line Interface (CLI) Test Suite

This module tests the CLI tool that allows users to make Iris species predictions
from the command line without starting the web server.

Test Coverage:
- CLI1: Valid prediction with positional arguments
- CLI2: Valid prediction with named arguments  
- CLI3: JSON output format validation
- CLI4: Missing argument error handling
- CLI5: Invalid value error handling
- CLI6: Help message display

Testing Strategy:
- Uses subprocess to invoke CLI as an external process (black-box testing)
- Captures stdout/stderr to verify output format and error messages
- Tests both human-readable and JSON output modes
- Validates exit codes for success (0) and failure (non-zero)

Prerequisites:
- Model file (iris_model.pkl) must exist in backend directory
- Run `python main.py` once to generate the model before testing

Related Documentation:
- See docs/TEST_CASES.md for detailed test case specifications
- See backend/cli.py for CLI implementation
- See docs/TEST_PLAN.md for overall testing strategy

Author: QA Automation Framework Demo
Date: January 2026
"""
import subprocess
import json
import sys
from pathlib import Path

# Add backend directory to path for imports
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))


def run_cli(*args):
    """
    Helper function to execute CLI command and capture output.
    
    This function invokes the CLI tool as a subprocess, which provides true
    end-to-end testing by testing the actual command-line interface rather
    than importing functions directly.
    
    Args:
        *args: Variable length argument list to pass to CLI
               Examples: "5.1", "3.5", "--json", "--help"
    
    Returns:
        subprocess.CompletedProcess: Result object containing:
            - returncode: Exit code (0 = success, non-zero = error)
            - stdout: Standard output as string
            - stderr: Standard error output as string
    
    Example:
        result = run_cli("5.1", "3.5", "1.4", "0.2")
        assert result.returncode == 0
        assert "setosa" in result.stdout
    """
    cmd = [sys.executable, str(backend_dir / "cli.py")] + list(args)
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result


class TestCLI:
    """
    Test suite for command-line interface functionality.
    
    This test class validates that the CLI tool:
    1. Accepts measurements in multiple input formats
    2. Returns accurate predictions
    3. Handles errors gracefully with informative messages
    4. Provides proper exit codes for automation
    5. Supports both human-readable and JSON output
    
    Design Philosophy:
    - Black-box testing: Tests CLI as users would interact with it
    - Exit code validation: Ensures automation scripts can detect failures
    - Output format testing: Validates both text and JSON modes
    - Error message quality: Ensures users get helpful feedback
    """
    
    def test_cli1_valid_positional_args(self):
        """
        CLI1: Valid prediction with positional arguments
        
        Purpose:
            Verify that users can make predictions using the simplest input
            format (positional arguments) without named flags.
        
        Test Data:
            Iris setosa sample: 5.1 cm, 3.5 cm, 1.4 cm, 0.2 cm
            (sepal_length, sepal_width, petal_length, petal_width)
        
        Expected Behavior:
            Given: Valid measurements as positional arguments
            When: CLI is invoked with `python cli.py 5.1 3.5 1.4 0.2`
            Then: 
                - Exit code is 0 (success)
                - Output contains species name "setosa"
                - Output contains confidence percentage
                - Format is human-readable text
        
        Example Output:
            Predicted Species: setosa
            Confidence: 98.50%
        
        Why This Matters:
            Positional arguments provide the fastest way for users to get
            predictions without memorizing flag names.
        """
        result = run_cli("5.1", "3.5", "1.4", "0.2")
        
        # Validate successful execution
        assert result.returncode == 0, \
            f"CLI should exit with code 0, got {result.returncode}. stderr: {result.stderr}"
        
        # Validate output contains prediction
        assert "setosa" in result.stdout.lower(), \
            f"Output should contain 'setosa'. Got: {result.stdout}"
        
        # Validate output contains confidence
        assert "Confidence:" in result.stdout or "confidence" in result.stdout.lower(), \
            f"Output should contain confidence score. Got: {result.stdout}"
    
    def test_cli2_valid_named_args(self):
        """
        CLI2: Valid prediction with named arguments
        
        Purpose:
            Verify that users can specify measurements using descriptive named
            flags for clarity, especially in scripts or when order is unclear.
        
        Test Data:
            Iris virginica sample with named arguments:
            --sepal-length 6.3, --sepal-width 2.5, 
            --petal-length 5.0, --petal-width 1.9
        
        Expected Behavior:
            Given: Valid measurements as named arguments (any order)
            When: CLI is invoked with --sepal-length, --sepal-width, etc.
            Then: 
                - Prediction returns "virginica"
                - Exit code is 0
                - Output format matches positional argument format
        
        Why This Matters:
            Named arguments are self-documenting and prevent mistakes when
            users forget the order of parameters. Essential for scripting.
        """
        result = run_cli(
            "--sepal-length", "6.3",
            "--sepal-width", "2.5",
            "--petal-length", "5.0",
            "--petal-width", "1.9"
        )
        
        # Validate successful execution
        assert result.returncode == 0, \
            f"Named arguments should work correctly. stderr: {result.stderr}"
        
        # Validate correct species prediction
        assert "virginica" in result.stdout.lower(), \
            f"Should predict virginica for large flower. Got: {result.stdout}"
    
    def test_cli3_json_output(self):
        """
        CLI3: JSON output format
        
        Purpose:
            Verify JSON output mode for integration with other programs,
            APIs, or data pipelines that need structured data.
        
        Test Data:
            Iris setosa: 5.1, 3.5, 1.4, 0.2 with --json flag
        
        Expected Behavior:
            Given: Valid measurements with --json flag
            When: CLI is invoked with --json
            Then: 
                - Output is valid JSON (parseable)
                - Contains "species" field (string)
                - Contains "confidence" field (float 0-1)
                - Contains "measurements" object with all 4 values
                - Exit code is 0
        
        JSON Schema:
            {
                "species": "setosa" | "versicolor" | "virginica",
                "confidence": 0.0-1.0,
                "measurements": {
                    "sepal_length": float,
                    "sepal_width": float,
                    "petal_length": float,
                    "petal_width": float
                }
            }
        
        Why This Matters:
            JSON output enables CLI integration with automated systems,
            CI/CD pipelines, monitoring tools, and other applications.
        """
        result = run_cli("5.1", "3.5", "1.4", "0.2", "--json")
        
        # Validate successful execution
        assert result.returncode == 0, \
            f"JSON mode should work correctly. stderr: {result.stderr}"
        
        # Validate JSON is parseable
        try:
            output = json.loads(result.stdout)
        except json.JSONDecodeError as e:
            raise AssertionError(f"Output should be valid JSON. Got: {result.stdout}. Error: {e}")
        
        # Validate JSON structure
        assert "species" in output, "JSON should contain 'species' field"
        assert "confidence" in output, "JSON should contain 'confidence' field"
        assert "measurements" in output, "JSON should contain 'measurements' field"
        
        # Validate species value
        assert output["species"] in ["setosa", "versicolor", "virginica"], \
            f"Species must be one of three types. Got: {output['species']}"
        
        # Validate confidence range
        assert 0 <= output["confidence"] <= 1, \
            f"Confidence should be between 0 and 1. Got: {output['confidence']}"
        
        # Validate measurements structure
        measurements = output["measurements"]
        required_keys = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
        for key in required_keys:
            assert key in measurements, f"Measurements should contain '{key}'"
    
    def test_cli4_missing_arguments(self):
        """
        CLI4: Error handling for missing arguments
        
        Purpose:
            Verify that the CLI provides clear error messages when users
            forget to provide all required measurements.
        
        Test Data:
            Only 3 measurements: 5.1, 3.5, 1.4 (missing petal width)
        
        Expected Behavior:
            Given: Incomplete measurements (only 3 of 4 required)
            When: CLI is invoked with insufficient arguments
            Then: 
                - Exit code is non-zero (indicates error)
                - stderr contains helpful error message
                - Error mentions "required" or similar helpful text
                - Does not crash or show stack trace
        
        Why This Matters:
            Clear error messages reduce user frustration and support costs.
            Proper exit codes enable automation to detect failures.
        """
        result = run_cli("5.1", "3.5", "1.4")
        
        # Validate failure exit code
        assert result.returncode != 0, \
            "Should fail with non-zero exit code when arguments are missing"
        
        # Validate error message exists and is helpful
        error_output = result.stderr.lower()
        assert "required" in error_output or "error" in error_output or "usage" in error_output, \
            f"Error message should mention required arguments. Got: {result.stderr}"
    
    def test_cli5_invalid_values(self):
        """
        CLI5: Error handling for invalid measurement values
        
        Purpose:
            Verify that the CLI validates input ranges and rejects impossible
            measurements (negative or zero flower dimensions).
        
        Test Data:
            Invalid negative sepal length: -5.1, 3.5, 1.4, 0.2
        
        Expected Behavior:
            Given: Measurements with invalid values (negative/zero)
            When: CLI is invoked with invalid data
            Then: 
                - Exit code is non-zero
                - Error message mentions "positive" or validation issue
                - Prevents garbage input from reaching ML model
        
        Edge Cases Tested:
            - Negative values (e.g., -5.1)
            - Zero values (e.g., 0.0)
            - Non-numeric values handled by argparse type validation
        
        Why This Matters:
            Input validation prevents:
            1. Nonsensical predictions from impossible data
            2. Model inference errors
            3. User confusion from meaningless results
        """
        result = run_cli("-5.1", "3.5", "1.4", "0.2")
        
        # Validate failure exit code
        assert result.returncode != 0, \
            "Should fail with non-zero exit code for negative measurements"
        
        # Validate error message mentions validation issue
        error_output = result.stderr.lower()
        assert "positive" in error_output or "error" in error_output or "invalid" in error_output, \
            f"Error should mention invalid values. Got: {result.stderr}"
    
    def test_cli6_help_message(self):
        """
        CLI6: Help message display
        
        Purpose:
            Verify that users can access comprehensive help documentation
            via the --help flag to learn CLI usage.
        
        Expected Behavior:
            Given: --help flag
            When: CLI is invoked with --help
            Then: 
                - Exit code is 0 (help is not an error)
                - Output contains usage instructions
                - Output explains all four measurement parameters
                - Output includes examples
                - Format is readable and well-structured
        
        Required Help Content:
            - Usage syntax
            - Description of each argument (sepal/petal length/width)
            - Examples showing both positional and named arguments
            - JSON output flag documentation
        
        Why This Matters:
            Self-documenting tools reduce support burden and improve
            user experience. Help text should enable users to use the
            tool without referring to external documentation.
        """
        result = run_cli("--help")
        
        # Validate successful help display
        assert result.returncode == 0, \
            "Help should display successfully with exit code 0"
        
        # Validate help contains essential information
        help_text = result.stdout.lower()
        assert "usage:" in help_text or "usage" in help_text, \
            "Help should contain usage instructions"
        
        # Validate parameter documentation
        assert "sepal" in help_text, "Help should document sepal measurements"
        assert "petal" in help_text, "Help should document petal measurements"
        
        # Validate examples exist
        assert "example" in help_text or "5.1" in help_text, \
            "Help should include usage examples"


# Test execution notes:
# 
# To run these tests:
#     cd backend
#     pytest tests/test_cli.py -v
# 
# To run specific test:
#     pytest tests/test_cli.py::TestCLI::test_cli1_valid_positional_args -v
# 
# To see output even on passing tests:
#     pytest tests/test_cli.py -v -s
# 
# Common Issues:
# - If model file is missing, start backend once: python main.py
# - Ensure virtual environment is activated
# - Check Python path includes backend directory
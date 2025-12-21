"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)
    def test_add_value_too_large(self):
        """Test that adding a value > 1,000,000 raises an exception."""
        # Arrange
        calc = Calculator()
        

        with pytest.raises(InvalidInputException):
            calc.add(1000001, 1)

    def test_add_value_too_small(self):
        """Test that adding a value < -1,000,000 raises an exception."""
        # Arrange
        calc = Calculator()
        
        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(-1000001, -1)
    def test_add_boundary_values(self): 
        """Test exact boundary values."""
        calc = Calculator()             
        assert calc.add(1000000, 0) == 1000000 
        assert calc.add(-1000000, 0) == -1000000
    def test_subtract_negative_result(self):
        """Test subtraction that results in a negative number."""
        calc = Calculator()
        assert calc.subtract(5, 10) == -5

    def test_subtract_zero(self):
        """Test subtracting zero."""
        calc = Calculator()
        assert calc.subtract(5, 0) == 5
    def test_validate_second_argument(self):
            """Kill mutants that stop validation after the first argument."""
            calc = Calculator()
            with pytest.raises(InvalidInputException):
                calc.add(1, 1000001)




class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 3
        expected = 7

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_too_large(self):
        """Kill mutant that removes validation from subtract."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.subtract(1000001, 1)

    def test_subtract_negative_result(self):
        calc = Calculator()
        assert calc.subtract(5, 10) == -5

    def test_subtract_zero(self):
        calc = Calculator()
        assert calc.subtract(5, 0) == 5



class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 3
        b = 4
        expected = 12

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_too_large(self):
        """Kill mutant that removes validation from multiply."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.multiply(1000001, 1)

    def test_multiply_by_zero(self):
        """Kill mutants that might return static values like a or b."""
        calc = Calculator()
        assert calc.multiply(5, 0) == 0
        assert calc.multiply(0, 5) == 0

    def test_multiply_negative(self):
        calc = Calculator()
        assert calc.multiply(3, -2) == -6
    def test_subtract_second_arg_too_large(self):
        """Kill mutant that only validates the first argument in subtract."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.subtract(1, 1000001)
    def test_multiply_second_arg_too_large(self):
        """Kill mutant that only validates the first argument in multiply."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.multiply(1, 1000001)

    def test_multiply_identity(self):
        """Kill mutant that returns 'a' or 'b' directly (e.g. return a)."""
        calc = Calculator()
        assert calc.multiply(5, 1) == 5
        assert calc.multiply(1, 5) == 5



class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 2
        expected = 5

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected
    def test_divide_decimal(self):  
        """Test division that results in a float."""
        calc = Calculator()         
        assert calc.divide(5, 2) == 2.5
    def test_divide_order(self):
        calc = Calculator()
        assert calc.divide(4, 2) == 2

    def test_divide_negative_result(self):
        calc = Calculator()
        assert calc.divide(-10, 2) == -5
        
    def test_divide_by_zero(self):
        calc = Calculator()

        with pytest.raises(ValueError):
            calc.divide(10, 0)

    def test_divide_too_large(self):
        """Kill mutant that removes validation from divide."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.divide(1000001, 1)





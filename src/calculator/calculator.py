"""
A simple calculator module with basic arithmetic operations.
"""


class InvalidInputException(Exception):
    """Exception raised when input values are outside the valid range."""
    pass


class Calculator:
    # 1. 定义最大值和最小值常量
    MAX_VALUE = 1000000
    MIN_VALUE = -1000000

    # 2. 添加验证方法 (参考 PPT Slide 36)
    def _validate_input(self, *values):
        """Validate that all input values are within the acceptable range."""
        for value in values:
            if value > self.MAX_VALUE or value < self.MIN_VALUE:
                raise InvalidInputException(
                    f"Input value {value} is outside the valid range "
                    f"[{self.MIN_VALUE}, {self.MAX_VALUE}]"
                )

    def add(self, a, b):
        # 3. 在计算前，先调用验证方法！
        self._validate_input(a, b) 
        return a + b

    def subtract(self, a, b):
        self._validate_input(a, b) # 建议其他方法也加上
        return a - b

    def multiply(self, a, b):
        self._validate_input(a, b) # 建议其他方法也加上
        return a * b

    def divide(self, a, b):
        self._validate_input(a, b) # 建议其他方法也加上
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b






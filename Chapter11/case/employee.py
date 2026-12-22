class Employee:
    """一次模拟雇员的简单尝试"""

    def __init__(self, first_name, last_name, annual_salary):
        """初始化属性"""
        self.first_name = first_name
        self.last_name = last_name
        self.annual_salary = annual_salary

    def give_raise(self, add_salary=5000):
        """加钱！必须加钱！"""
        self.annual_salary += add_salary







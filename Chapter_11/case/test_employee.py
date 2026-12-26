import pytest
from employee import Employee

@pytest.fixture
def whoever():
    """一个可供测试用的雇员"""
    whoever = Employee('Alexander', 'Hamilton', 70000000)
    return whoever

def test_give_default_raise(whoever):
    """测试方法是否会使用默认值更改薪资"""
    whoever.give_raise()
    assert whoever.annual_salary == 70005000

def test_give_custom_raise(whoever):
    """测试方法是否可以增加500000年薪"""
    whoever.give_raise(500000)
    assert whoever.annual_salary == 70500000





















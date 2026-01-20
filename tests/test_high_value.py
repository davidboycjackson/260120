from lib.high_value import *

# test init
def test_high_value_init_3_and_5():
    high_value = HighValue(3, 5)
    assert high_value.value_first == 3
    assert high_value.value_second == 5

# check get highest
def test_high_value_get_highest():
    # if first higher
    high_value_first = HighValue(8, 5)
    assert high_value_first.get_highest() == "First value is higher"
    
    # if second higher
    high_value_second = HighValue(3, 5)
    assert high_value_second.get_highest() == "Second value is higher"
    
    # if equal
    high_value_equal = HighValue(3, 3)
    assert high_value_equal.get_highest() == "Values are equal"
    
# check increment
def test_high_value_add():
    high_value = HighValue(3, 3)
    
    # check first increment
    high_value.add(2, "first")
    assert high_value.value_first == 5
    
    # check second increment
    high_value.add(-1, "second")
    assert high_value.value_second == 2
    
def test_high_value_sequence():
    high_value = HighValue(1, 2)
    high_value.add(0, "first")
    high_value.add(10, "second")
    assert high_value.get_highest() == "Second value is higher"
    
    high_value.add(100, "first")
    high_value.add(-100, "second")
    assert high_value.get_highest() == "First value is higher"
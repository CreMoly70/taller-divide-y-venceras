from src.merge_sort import merge_sort

def test_merge_sort_simple():
    arr = [5,3,8,1]
    cmp = lambda a,b: a < b
    result = merge_sort(arr, cmp)
    assert result == [1,3,5,8]

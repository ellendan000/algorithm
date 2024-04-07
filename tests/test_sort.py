import algorithm.sort as s 

givenArray = [9, 1, 6, 2, 4, 8, 3, 5, 7]
expectArray = [1, 2, 3, 4, 5, 6, 7, 8, 9]

def test_selection_sort():
    assert s.selection_sort(givenArray) == expectArray

def test_quick_sort():
    assert s.quick_sort(givenArray) == expectArray

def test_merge_sort():
    assert s.merge_sort(givenArray) == expectArray
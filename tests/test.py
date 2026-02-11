from mypackage import myModule

def test_top_n():

    """
    make sure top_n works correctly
    """

    assert myModule.top_n([8,2,7,4], 3) == [8,7,4], 'incorrect'
    assert myModule.top_n([10,6,17,20,21], 4) == [21,20,17,10], 'incorrect'
    assert myModule.top_n([55,7,8,12,44,23,22,78], 5) == [78,55,44,23,22], 'incorrect'
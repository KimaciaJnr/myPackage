from myPackage import mymodule

def test_top_n():
    """makes sure top_n works correctly"""

    assert mymodule.top_n([8,3,2,7,4], 3) == [8,7,4],  'incorrect'
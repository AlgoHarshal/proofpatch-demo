from discounts import discount as _repro_target


def test_regression():
    observed = _repro_target(*[9900, 'SAVE10'])
    if observed != 990:
        raise AssertionError('proofpatch regression')

import pytest
from strategy import race_time, best_strategies, validate_plan

def test_pit_loss_is_added():
    one=race_time([("soft",10)])
    two=race_time([("soft",5),("soft",5)])
    assert two-one == pytest.approx(22.0-0.12*25)

def test_safety_car_changes_pit_loss_only():
    normal=race_time([("soft",5),("hard",5)])
    sc=race_time([("soft",5),("hard",5)],safety_car=True)
    assert normal-sc == pytest.approx(10.0)

def test_plans_are_valid_and_sorted():
    res=best_strategies(40)
    assert [t for t,_ in res]==sorted(t for t,_ in res)
    assert all(validate_plan(p,40) for _,p in res)

def test_invalid_stint_rejected():
    with pytest.raises(ValueError): race_time([("ultra",10)])

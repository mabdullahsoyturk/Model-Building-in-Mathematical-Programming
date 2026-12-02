import gamspy as gp


def test_gamspy_solves_trivial_lp() -> None:
    m = gp.Container()
    x = gp.Variable(m, "x", type="free")
    c = gp.Equation(m, "c")
    c[...] = x <= 10
    model = gp.Model(
        m, "trivial", equations=[c], problem="LP", sense="max", objective=x
    )
    model.solve()
    assert model.objective_value == 10

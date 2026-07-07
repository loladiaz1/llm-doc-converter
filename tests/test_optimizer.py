from llmdoc.optimizers.whitespace import WhitespaceOptimizer


def test_optimizer_placeholder():
    optimizer = WhitespaceOptimizer()
    assert optimizer is not None

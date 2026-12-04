from models import Donut, Spaceship, Square, Triangle
from store_shapes import create_shapes, store_shapes


def test_create_shapes_count_and_kinds():
    shapes = create_shapes(count=10)
    assert len(shapes) == 20
    assert isinstance(shapes[0], Donut)
    assert isinstance(shapes[5], Triangle)
    assert isinstance(shapes[-1], Spaceship)
    assert shapes[-1].move.xspeed > 0
    assert all(isinstance(s, Square) for s in shapes[9:-1])


def test_store_shapes_can_be_loaded_again(repo):
    shapes = create_shapes(count=5)
    store_shapes(repo, shapes)
    assert repo.load_all() == shapes

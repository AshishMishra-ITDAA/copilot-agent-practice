import pytest

from task_manager import add_task, complete_task, delete_task, get_tasks, tasks


@pytest.fixture(autouse=True)
def reset_tasks():
    tasks.clear()
    yield
    tasks.clear()


def test_add_task():
    result = add_task("Learn GitHub Copilot")

    assert result == [{"title": "Learn GitHub Copilot", "completed": False}]
    assert get_tasks() == result


def test_reject_empty_task():
    with pytest.raises(ValueError):
        add_task("")

    assert get_tasks() == []


def test_reject_whitespace_only_task():
    with pytest.raises(ValueError):
        add_task(" \t\n")

    assert get_tasks() == []


def test_complete_task():
    add_task("Learn GitHub Copilot")
    add_task("Write tests")

    complete_task(0)
    complete_task(0)

    assert get_tasks() == [
        {"title": "Learn GitHub Copilot", "completed": True},
        {"title": "Write tests", "completed": False},
    ]


def test_delete_task():
    add_task("Learn GitHub Copilot")
    add_task("Write tests")

    delete_task(0)

    assert get_tasks() == [{"title": "Write tests", "completed": False}]
    delete_task(0)
    assert get_tasks() == []


def test_get_tasks():
    assert get_tasks() == []
    add_task("Learn GitHub Copilot")
    add_task("Write tests")

    assert get_tasks() == [
        {"title": "Learn GitHub Copilot", "completed": False},
        {"title": "Write tests", "completed": False},
    ]


@pytest.mark.parametrize("operation", [complete_task, delete_task])
@pytest.mark.parametrize("index", [-1, 1])
def test_invalid_task_index(operation, index):
    add_task("Learn GitHub Copilot")

    with pytest.raises(IndexError):
        operation(index)

    assert get_tasks() == [{"title": "Learn GitHub Copilot", "completed": False}]

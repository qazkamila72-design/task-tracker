from models import Task


def test_complete_normal():
    task = Task("Есеп тапсыру", "2026-12-30", done=False)
    task.complete()
    assert task._done is True


def test_complete_already_done():
    task = Task("Тест жазу", "2026-12-31", done=True)
    task.complete()
    assert task._done is True


if __name__ == "__main__":
    test_complete_normal()
    test_complete_already_done()
    print("Барлық тест сәтті өтті")
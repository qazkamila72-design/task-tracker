class Task:
    def __init__(self, title, deadline, done=False):
        self._title = title
        self._deadline = deadline
        self._done = done

    def __str__(self):
        status = "орындалды" if self._done else "орындалмады"
        return f"Task(title={self._title!r}, deadline={self._deadline!r}, status={status})"

    def complete(self):
        self._done = True
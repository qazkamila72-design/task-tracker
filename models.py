class Task:
    def __init__(self, title, deadline, done=False):
        self._title = title
        self._deadline = deadline
        self._done = done

    def complete(self):
        """Тапсырманы орындалды деп белгілейді."""
        if not self._done:
            self._done = True
    def __str__(self):
        status = "Орындалды" if self._done else "Орындалмады"
        return f"{self._title} | {self._deadline} | {status}"
 if __name__ == "__main__":
    t = Task("Есеп тапсыру", "2026-12-31")
    print(t)
    t.complete()
    print(t)
    def is_done(self):
        """Тапсырманың орындалу күйін қайтарады."""
        return self._done
    def is_done(self):
        """Тапсырманың орындалу күйін қайтарады."""
        return self._done


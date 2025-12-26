import time
class Timer:
    def __enter__(self):
        self.start = time.time()

    def __exit__(self, exc_type, exc_val, exc_tb):
        end = time.time()
        print("Время выполнения:", end - self.start)


with Timer():
    time.sleep(1)
print()

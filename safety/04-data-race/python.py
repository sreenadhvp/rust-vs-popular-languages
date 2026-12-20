# CPython's GIL often hides this race, but `counter += 1` is still not atomic.
# The GIL also means the threads never run in parallel.
import threading
N = 1_000_000
counter = 0
def work():
    global counter
    for _ in range(N):
        counter += 1
ts = [threading.Thread(target=work) for _ in range(4)]
for t in ts: t.start()
for t in ts: t.join()
note = "" if counter == 4 * N else "   <- lost updates"
print(f"Python : expected 4000000, got {counter}{note}")

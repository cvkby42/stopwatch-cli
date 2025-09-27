import time

def main():
    print("Press Enter to start, Enter to lap, Ctrl+C to stop.")
    input()
    start = time.time()
    last = start
    lap = 1
    try:
        while True:
            input()
            now = time.time()
            print(f"Lap {lap}: {now-last:.3f}s | Total: {now-start:.3f}s")
            last = now
            lap += 1
    except KeyboardInterrupt:
        end = time.time()
        print(f"Stopped. Total: {end-start:.3f}s")

if __name__ == "__main__":
    main()

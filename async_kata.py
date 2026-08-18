import asyncio
import time


# Allow a maximum of 3 tasks to run at the same time
semaphore = asyncio.Semaphore(3)


async def fetch_result(source: str) -> str:
    async with semaphore:
        start_time = time.strftime("%H:%M:%S")
        print(f"[{start_time}] Starting {source}")

        # Simulate waiting for an API or network request
        await asyncio.sleep(1)

        finish_time = time.strftime("%H:%M:%S")
        print(f"[{finish_time}] Finished {source}")

        return f"Result from {source}"


async def main() -> None:
    sources = [
        "Source 1",
        "Source 2",
        "Source 3",
        "Source 4",
        "Source 5",
        "Source 6",
        "Source 7",
        "Source 8",
        "Source 9",
        "Source 10",
    ]

    start = time.perf_counter()

    results = await asyncio.gather(
        *[fetch_result(source) for source in sources]
    )

    total_time = time.perf_counter() - start

    print("\nAll results:")
    for result in results:
        print(result)

    print(f"\nTotal runtime: {total_time:.2f} seconds")


asyncio.run(main())

# concurrent_demo.py
import asyncio

async def count(name: str, delay: float, limit: int):
    """Prints `name` every `delay` seconds, `limit` times."""
    for i in range(1, limit + 1):
        print(f"{name} tick {i}")
        await asyncio.sleep(delay)      # pause without blocking other coroutines
    print(f"{name} finished!")

async def main():
    # Create two tasks that start right away
    task1 = asyncio.create_task(count("🔴 Red", 0.7, 5))
    task2 = asyncio.create_task(count("🔵 Blue", 0.5, 7))

    # `await` them both – `asyncio.gather` is a handy shortcut
    await asyncio.gather(task1, task2)

# Run the whole thing
asyncio.run(main())

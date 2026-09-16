import asyncio

async def fetch_name(delay: float, name: str) -> str:
    await asyncio.sleep(delay)
    return name

async def main() -> None:
    result = await fetch_name(0.01, "python")
    print(result)

if __name__ == "__main__":
    asyncio.run(main())


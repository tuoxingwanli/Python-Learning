import asyncio

async def sequential() -> list[str]:
    return [await fetch_name(0.02, name) for name in ("a", "b", "c")]


async def concurrent() -> list[str]: 
    tasks: list[asyncio.Task[str]] = []
    async with asyncio.TaskGroup() as group:
        for name in ("a", "b", "c"):
            tasks.append(group.create_task(fetch_name(0.02, name)))  # noqa: F821

        return [task.result() for task in tasks]    
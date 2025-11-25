import asyncio

from app.pipeline.pipeline import Pipeline
from app import config

async def main() -> None:
    pipeline = Pipeline(
        items_count=config.ITEMS_COUNT,
        workers_count=config.WORKERS_COUNT,
        raw_queue_size=config.RAW_QUEUE_MAXSIZE,
        processed_queue_size=config.PROCESSED_QUEUE_MAXSIZE
    )
    await pipeline.run()


if __name__ == "__main__":
    asyncio.run(main())

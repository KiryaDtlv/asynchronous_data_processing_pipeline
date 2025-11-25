import asyncio
from typing import Iterable

from app.pipeline.aggregator import Aggregator
from app.pipeline.worker import Worker
from app.pipeline.data_generator import DataGenerator
from app.domain.models import Item
from app import config


class Pipeline:
    def __init__(
        self,
        items_count: int,
        workers_count: int = 3,
        raw_queue_size: int = 0,
        processed_queue_size: int = 0,
    ) -> None:
        self.items_count = items_count
        self.workers_count = workers_count

        self.raw_queue: asyncio.Queue[Item] = asyncio.Queue(raw_queue_size)
        self.processed_queue: asyncio.Queue[Item] = asyncio.Queue(
            processed_queue_size
        )

        self.generator = DataGenerator(self.raw_queue, items_count=self.items_count)
        self.workers: list[Worker] = [
            Worker(worker_id=i, input_q=self.raw_queue, output_q=self.processed_queue)
            for i in range(1, self.workers_count + 1)
        ]
        self.aggregator = Aggregator(self.processed_queue, items_count=self.items_count)

    def _cancel_tasks(self, tasks: Iterable[asyncio.Task]) -> None:
        for task in tasks:
            task.cancel()

    async def run(self) -> None:
        tasks: list[asyncio.Task] = []

        asyncio.create_task(self.generator.run(), name="generator")

        for worker in self.workers:
            tasks.append(asyncio.create_task(worker.run(), name=f"worker-{worker.id}"))

        agg_task = asyncio.create_task(self.aggregator.run(), name="aggregator")
        
        await agg_task

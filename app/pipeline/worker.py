import asyncio
import random

from app.domain.models import Item


class Worker:
    def __init__(
        self,
        worker_id: int,
        input_q: asyncio.Queue[Item],
        output_q: asyncio.Queue[Item],
    ) -> None:
        self.id = worker_id
        self._output_q = output_q
        self._input_q = input_q

    async def run(self) -> None:
        while True:
            item = await self._input_q.get()
            await asyncio.sleep(random.uniform(0.1, 1.0))
            item.mark_processed()
            print(f"[ВОРКЕР {self.id}] -> {item}")
            await self._output_q.put(item)
        
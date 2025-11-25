import asyncio

from app.domain.models import Item


class Aggregator:
    def __init__(
        self,
        input_q: asyncio.Queue[Item],
        items_count: int,
    ) -> None:
        self._input_q = input_q
        self._items_count = items_count

    async def run(self) -> None:
        received = 0

        while received < self._items_count:
            item = await self._input_q.get()

            print(f"[АГРЕГАТОР] <- {item}")
            received += 1
            self._input_q.task_done()

        print("[АГРЕГАТОР] собрал все результаты")
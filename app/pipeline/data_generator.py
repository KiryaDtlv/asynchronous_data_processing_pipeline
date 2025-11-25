import asyncio
import random

from app.domain.models import Item


class DataGenerator:
    def __init__(
        self,
        output_q: asyncio.Queue[Item],
        items_count: int
    ) -> None:
        self._output_q = output_q
        self._items_count = items_count

    async def run(self) -> None:
        for i in range(self._items_count):
            await asyncio.sleep(random.uniform(0.0, 0.5))
            item = Item(id=i)
            print(f"[ГЕНЕРАТОР] -> {item}")
            await self._output_q.put(item)
        
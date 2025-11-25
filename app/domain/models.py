from dataclasses import dataclass

from app.domain.enums import ItemStatus


@dataclass
class Item:
    id: int
    status: ItemStatus = ItemStatus.RAW

    def mark_processed(self):
        self.status = ItemStatus.PROCESSED
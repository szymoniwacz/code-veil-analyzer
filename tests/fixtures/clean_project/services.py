"""Business logic for clean sample project."""


def process_order(order_id: int) -> dict[str, int]:
    total = order_id * 10
    return {"order_id": order_id, "total": total}

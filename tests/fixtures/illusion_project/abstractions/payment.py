"""Illusion fixture: shallow abstraction."""


class PaymentBase:
    def charge(self, amount: int) -> int:
        return amount

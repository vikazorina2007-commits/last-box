"""Бизнес-логика магазина: остатки и резервы. Про HTTP здесь ничего нет."""
class ShopError(Exception):
    """Бизнес-отказ: HTTP-статус и код ошибки."""
    def __init__(self, status, code):
        super().__init__(code)
        self.status = status
        self.code = code
class Shop:
    def __init__(self, stock):
        self.available = dict(stock)  # артикул -> сколько свободно
        self.active = {}  # id резерва -> (артикул, количество)
        self.used_ids = set()  # все id успешных резервов
    def reserve(self, reservation_id, sku, quantity):
        # порядок проверок взят из задания
        if reservation_id in self.used_ids:
            raise ShopError(409, "duplicate_id")
        if sku not in self.available:
            raise ShopError(404, "unknown_sku")
        if quantity < 1:
            raise ShopError(422, "invalid_quantity")
        if quantity > self.available[sku]:
            raise ShopError(409, "insufficient_stock")
        self.available[sku] -= quantity
        self.active[reservation_id] = (sku, quantity)
        self.used_ids.add(reservation_id)
    def cancel(self, reservation_id):
        if reservation_id not in self.active:
            raise ShopError(404, "not_active")

        sku, quantity = self.active.pop(reservation_id)
        self.available[sku] += quantity
    def state(self):
        return {
            "available": dict(self.available),
            "active_ids": sorted(self.active),
        }


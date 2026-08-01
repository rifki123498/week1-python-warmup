print("Hello, world!")
name: str = "Rifqi"
print (name)
def total_cost(prices: list[float], tax_rate: float = 0.09) -> float:
    return sum(prices) * (1 + tax_rate)
print(total_cost([100.0, 200.0,]))


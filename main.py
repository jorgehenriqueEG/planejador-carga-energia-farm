def calcular_custo_energia(galpoes):
    consumo_base = 100
    tarifa = 0.80
    consumo_total = consumo_base
    for g in galpoes:
        if g['ocupacao'] > 50:
            consumo_total += g['consumo_kwh']
    custo_total = consumo_total * tarifa
    return custo_total

galpoes = [
    {'nome': 'A', 'ocupacao': 80, 'consumo_kwh': 50},
    {'nome': 'B', 'ocupacao': 40, 'consumo_kwh': 60},
    {'nome': 'C', 'ocupacao': 90, 'consumo_kwh': 45},
    {'nome': 'D', 'ocupacao': 60, 'consumo_kwh': 55}
]

resultado = calcular_custo_energia(galpoes)
print(f'Custo Total: R$ {resultado:.2f}')
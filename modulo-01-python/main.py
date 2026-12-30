from buffer_leituras import registrar_leitura, resumo_leituras

leituras = []
registrar_leitura(leituras, 25.0, limite=2)
registrar_leitura(leituras, 26.0, limite=2)
registrar_leitura(leituras, 27.0, limite=2)

print(leituras)              # espera [26.0, 27.0]
print(resumo_leituras(leituras))
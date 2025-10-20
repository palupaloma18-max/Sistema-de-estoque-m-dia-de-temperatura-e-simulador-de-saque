#Cálculo da média de temperatura semanais 

temperatura = [] #lista para guardar os números

for dia in range(7):
    temp = float(input (f"Digite a temperatura do dia {dia + 1}: "))
    temperatura.append(temp)


media = sum(temperatura)/7 #sum soma todos os valores (preciso quando usar loop.)
maior = max(temperatura)
menor = min(temperatura)


print("Resultados da semana:")
print(f"Média da temperatura: {media:.1f}°C.")
print(f"A maior temperatura: {maior:.1f}°C.")
print(f"A menor temperatura: {menor:.1f}°C.")

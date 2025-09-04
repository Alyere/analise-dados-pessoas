alturas = []
generos = []
num_pessoas = 15

for i in range(num_pessoas):
    while True:
        try:
            altura = float(input(f"Digite a altura da pessoa {i+1} (em metros): "))
            alturas.append(altura)
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite um número para a altura.")

    while True:
        genero = input(f"Digite o gênero da pessoa {i+1} (M/F): ").upper()
        if genero in ['M', 'F']:
            generos.append(genero)
            break
        else:
            print("Entrada inválida. Por favor, digite 'M' para Masculino ou 'F' para Feminino.")

# A maior e a meor altura 
maior_altura = max(alturas)
menor_altura = min(alturas)

print(f"\nA maior altura do grupo é: {maior_altura:.2f} metros")
print(f"A menor altura do grupo é: {menor_altura:.2f} metros")

# A media de altura do gênero M
alturas_masculino = [alturas[i] for i in range(num_pessoas) if generos[i] == 'M']
if alturas_masculino:
    media_altura_masculino = sum(alturas_masculino) / len(alturas_masculino)
    print(f"A média de altura das pessoas do gênero Masculino é: {media_altura_masculino:.2f} metros")
else:
    print("Não há pessoas do gênero Masculino para calcular a média de altura.")

# O numero de pessoas do gênero F
numero_feminino = generos.count('F')
print(f"O número de pessoas do gênero Feminino é: {numero_feminino}")
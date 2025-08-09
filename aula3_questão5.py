# Solicita o gênero
genero = input("Digite seu gênero (M/F): ").upper()

# Solicita a idade
idade = int(input("Digite sua idade: "))

# Solicita tempo de serviço
tempo_servico = int(input("Digite seu tempo de serviço (em anos): "))

# Verifica as regras de aposentadoria
pode_aposentar = (
    (genero == "F" and idade > 60) or
    (genero == "M" and idade > 65) or
    (tempo_servico >= 30) or
    (idade >= 60 and tempo_servico >= 25)
)

# Mostra o resultado
print(pode_aposentar)

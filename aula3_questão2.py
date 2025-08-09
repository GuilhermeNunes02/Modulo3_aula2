# Solicita a idade de Juliana
idade_juliana = int(input("Digite a idade de Juliana: "))

# Solicita a idade de Cris
idade_cris = int(input("Digite a idade de Cris: "))

# Verifica se pelo menos uma pessoa é maior de 17 anos
pode_entrar = idade_juliana > 17 or idade_cris > 17
nao_pode = idade_juliana <= 17 and idade_cris <= 17

# Imprime o resultado (True ou False)
print("Podem entrar no bar", pode_entrar)
print("Não podem entrar no bar:", nao_pode)

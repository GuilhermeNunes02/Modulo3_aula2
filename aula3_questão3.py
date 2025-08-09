# Pergunta a idade do usuário
idade = int(input("Digite sua idade: "))

# Pergunta se já jogou pelo menos 3 jogos (True ou False)
ja_jogou = input("Já jogou pelo menos 3 jogos de tabuleiro? (True/False): ") == "True"

# Pergunta quantas vezes venceu
vitorias = int(input("Quantos jogos já venceu? "))

# Verifica as condições para ingresso no clube
apto = (16 <= idade <= 18) and ja_jogou and (vitorias >= 1)

# Mostra o resultado
print("Apto para ingressar no clube de jogos de tabuleiro:", apto)

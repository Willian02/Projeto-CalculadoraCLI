import argparse

# Configura o parser para processar os argumentos da linha de comando.
parser = argparse.ArgumentParser(description="CLI de Calculadora")

# Define os argumentos que o script espera receber do usuário.
parser.add_argument("--op", help="Operação a ser feita (soma, sub, div, multi)")
parser.add_argument("--num1", type=int, help="Número 1 da conta")
parser.add_argument("--num2", type=int, help="Número 2 da conta")

# Lê e processa os argumentos que foram de fato fornecidos na execução.
args = parser.parse_args()

# Inicializa a variável para armazenar o valor final do cálculo.
result = 0

# Bloco de decisão para executar a operação matemática correta.
if args.op == "soma":
    result = args.num1 + args.num2
elif args.op == "sub":
    result = args.num1 - args.num2
elif args.op == "div":
    # Validação específica para evitar o erro de divisão por zero.
    if args.num2 == 0:
        print("Não pode dividir por zero")
        exit()  # Encerra o script se a condição for atendida.
    else:
        result = args.num1 / args.num2
elif args.op == "multi":
    result = args.num1 * args.num2
else:
    # Resposta padrão para o caso de uma operação não reconhecida.
    print("Operação inexistente")
    exit()  # Encerra o script.

# Imprime o resultado final da operação no console.
print(f"Resultado = {result}")
#Importa do colorama os recursos para usar cores e estilos no terminal
from colorama import Fore, Style, init

#Inicializa o colorama
init(autoreset=True)

#Lista com os níveis do reservatório
niveis = [1, 2, 3, 4, 5]

#Definir mensagem e cor
def verificar_nivel(nivel):
    if nivel == 1:
        return "Muito baixo (CRÍTICO)", Fore.RED
    elif nivel == 2:
        return "Baixo", Fore.YELLOW
    elif nivel == 3:
        return "Médio", Fore.GREEN
    elif nivel == 4:
        return "Alto", Fore.CYAN
    elif nivel == 5:
        return "Muito alto (ALERTA)", Fore.BLUE
    else:
        return "Nível desconhecido", Fore.WHITE

#Simulação do monitoramento
print("=== Monitoramento do Reservatório ===")

for nivel in niveis:
    mensagem, cor = verificar_nivel(nivel)
    print(cor + f"Nível {nivel}: {mensagem}")

#Restaurar estilo
print(Style.RESET_ALL)
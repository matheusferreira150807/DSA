# -*- coding: utf-8 -*-
"""
====================================================================
 GS2026.1 - Programação Aplicada ao Monitoramento de Missão Espacial
====================================================================
 Sistema simples de monitoramento de uma missão espacial experimental.

 Estruturas utilizadas (exigidas pela atividade):
   - Estruturas condicionais ......... if / elif / else
   - Laços de repetição .............. while / for
   - Vetores / listas ................ lista "historico" de leituras
   - Funções ......................... organização de todo o programa

 Recursos extras (opcionais da atividade):
   - Cores no terminal (códigos ANSI)
   - Animações simples (efeito de "carregando")
   - Simulação contínua dos sensores

 Autor(es): Grupo GS2026.1
====================================================================
"""

import random   # gerar dados simulados dos sensores
import time     # criar as animações / pausas
import os       # limpar a tela do terminal


# ====================================================================
# 1. CONFIGURAÇÕES GLOBAIS
# ====================================================================

# Cores ANSI para deixar o terminal mais legível
class Cores:
    RESET     = "\033[0m"
    NEGRITO   = "\033[1m"
    VERMELHO  = "\033[91m"
    VERDE     = "\033[92m"
    AMARELO   = "\033[93m"
    AZUL      = "\033[94m"
    CIANO     = "\033[96m"
    BRANCO    = "\033[97m"

# Limites de segurança da missão (regras de verificação automática)
LIMITE_TEMPERATURA = 80   # acima disso -> superaquecimento
LIMITE_ENERGIA     = 20   # abaixo disso -> economia de energia

# VETOR / LISTA que guarda TODAS as leituras realizadas (o "histórico")
historico = []


# ====================================================================
# 2. FUNÇÕES UTILITÁRIAS (tela, animação, entrada de dados)
# ====================================================================

def limpar_tela():
    """Limpa o terminal (compatível com Windows e Linux/Mac)."""
    os.system("cls" if os.name == "nt" else "clear")


def pausa_animada(mensagem, repeticoes=3, intervalo=0.3):
    """Mostra uma animação simples de '...' (efeito de processamento)."""
    print(Cores.CIANO + mensagem, end="", flush=True)
    for _ in range(repeticoes):          # laço FOR -> animação
        time.sleep(intervalo)
        print(".", end="", flush=True)
    print(Cores.RESET)
    time.sleep(intervalo)


def cabecalho(titulo):
    """Imprime um cabeçalho padronizado para as telas."""
    print(Cores.AZUL + Cores.NEGRITO + "=" * 56)
    print(f"   {titulo}")
    print("=" * 56 + Cores.RESET)


def ler_numero(mensagem, minimo, maximo):
    """
    Lê um número do teclado com validação.
    Repete (laço WHILE) até o usuário digitar um valor válido dentro
    da faixa permitida [minimo, maximo].
    """
    while True:                                  # laço WHILE -> validação
        entrada = input(Cores.BRANCO + mensagem + Cores.RESET).strip()
        entrada = entrada.replace(",", ".")      # aceita vírgula decimal
        try:
            valor = float(entrada)
        except ValueError:                       # condicional via exceção
            print(Cores.VERMELHO + "  ! Valor inválido. Digite um número." + Cores.RESET)
            continue
        if valor < minimo or valor > maximo:     # estrutura CONDICIONAL
            print(Cores.VERMELHO +
                  f"  ! Fora da faixa permitida ({minimo} a {maximo})." +
                  Cores.RESET)
            continue
        return valor


def ler_comunicacao():
    """Lê o status da comunicação: 1 = ativa, 0 = sem sinal."""
    while True:
        entrada = input(Cores.BRANCO +
                        "Comunicação ativa? (1 = SIM / 0 = NÃO): " +
                        Cores.RESET).strip()
        if entrada in ("0", "1"):
            return int(entrada)
        print(Cores.VERMELHO + "  ! Digite apenas 0 ou 1." + Cores.RESET)


# ====================================================================
# 3. ANÁLISE / VERIFICAÇÃO AUTOMÁTICA
# ====================================================================

def analisar_leitura(temperatura, energia, comunicacao):
    """
    Aplica as regras de verificação automática exigidas na atividade
    e devolve uma lista de alertas + o status operacional geral.

        Temperatura > 80  -> Alerta de superaquecimento
        Energia     < 20  -> Economia de energia
        Comunicação = 0   -> Falha de comunicação
    """
    alertas = []   # VETOR / LISTA de alertas desta leitura

    # --- Estruturas CONDICIONAIS aplicando as regras da tabela ---
    if temperatura > LIMITE_TEMPERATURA:
        alertas.append("ALERTA DE SUPERAQUECIMENTO (temperatura > 80°C)")

    if energia < LIMITE_ENERGIA:
        alertas.append("ECONOMIA DE ENERGIA (energia < 20%)")

    if comunicacao == 0:
        alertas.append("FALHA DE COMUNICAÇÃO (sem sinal)")

    # --- Define o status operacional geral da missão ---
    if comunicacao == 0 or len(alertas) >= 2:
        status = "CRITICO"
    elif len(alertas) == 1:
        status = "ALERTA"
    else:
        status = "NORMAL"

    return alertas, status


def cor_do_status(status):
    """Retorna a cor ANSI correspondente a cada status."""
    if status == "NORMAL":
        return Cores.VERDE
    elif status == "ALERTA":
        return Cores.AMARELO
    else:                       # CRITICO
        return Cores.VERMELHO


# ====================================================================
# 4. FUNCIONALIDADES DO MENU
# ====================================================================

def registrar_leitura(temperatura, energia, comunicacao):
    """Cria o registro da leitura (dicionário) e guarda no histórico."""
    alertas, status = analisar_leitura(temperatura, energia, comunicacao)
    leitura = {
        "id": len(historico) + 1,
        "momento": time.strftime("%d/%m/%Y %H:%M:%S"),
        "temperatura": temperatura,
        "energia": energia,
        "comunicacao": comunicacao,
        "alertas": alertas,
        "status": status,
    }
    historico.append(leitura)   # adiciona ao VETOR / LISTA
    return leitura


def inserir_dados():
    """[1] Cadastro manual das informações pelo usuário."""
    limpar_tela()
    cabecalho("INSERIR DADOS (entrada manual dos sensores)")
    temperatura = ler_numero("Temperatura da nave (°C) [-100 a 200]: ", -100, 200)
    energia     = ler_numero("Nível de energia (%) [0 a 100]:        ", 0, 100)
    comunicacao = ler_comunicacao()

    pausa_animada("\nRegistrando leitura")
    leitura = registrar_leitura(temperatura, energia, comunicacao)
    print(Cores.VERDE + "Leitura registrada com sucesso!" + Cores.RESET)
    exibir_leitura(leitura)
    input("\nPressione ENTER para voltar ao menu...")


def simular_dados():
    """[2] Simula uma entrada de dados vinda dos sensores (aleatória)."""
    limpar_tela()
    cabecalho("SIMULAR DADOS (sensores automáticos)")
    pausa_animada("Lendo sensores")

    temperatura = round(random.uniform(10, 110), 1)   # pode ultrapassar 80
    energia     = random.randint(0, 100)              # pode ficar abaixo de 20
    comunicacao = random.randint(0, 1)                # pode falhar

    leitura = registrar_leitura(temperatura, energia, comunicacao)
    print(Cores.VERDE + "Dados simulados gerados e registrados!" + Cores.RESET)
    exibir_leitura(leitura)
    input("\nPressione ENTER para voltar ao menu...")


def exibir_leitura(leitura):
    """Mostra uma única leitura formatada na tela."""
    cor = cor_do_status(leitura["status"])
    comunic = "ATIVA" if leitura["comunicacao"] == 1 else "SEM SINAL"

    print()
    print(Cores.NEGRITO + f"  Leitura #{leitura['id']} - {leitura['momento']}" + Cores.RESET)
    print(f"  Temperatura : {leitura['temperatura']} °C")
    print(f"  Energia     : {leitura['energia']} %")
    print(f"  Comunicação : {comunic}")
    print(cor + Cores.NEGRITO + f"  STATUS GERAL: {leitura['status']}" + Cores.RESET)

    if leitura["alertas"]:                 # condicional: existe algum alerta?
        print(Cores.VERMELHO + "  Alertas:")
        for alerta in leitura["alertas"]:  # laço FOR percorrendo o vetor
            print(f"    -> {alerta}")
        print(Cores.RESET, end="")
    else:
        print(Cores.VERDE + "  Nenhum alerta. Missão em condições normais." + Cores.RESET)


def visualizar_status():
    """[3] Mostra o status da última leitura realizada."""
    limpar_tela()
    cabecalho("STATUS ATUAL DA MISSÃO")
    if not historico:                      # condicional: lista vazia?
        print(Cores.AMARELO + "Nenhuma leitura registrada ainda." + Cores.RESET)
    else:
        exibir_leitura(historico[-1])      # último item do vetor
    input("\nPressione ENTER para voltar ao menu...")


def executar_analise():
    """[4] Análise geral de TODAS as leituras do histórico."""
    limpar_tela()
    cabecalho("ANÁLISE GERAL DA MISSÃO")
    if not historico:
        print(Cores.AMARELO + "Não há dados para analisar." + Cores.RESET)
        input("\nPressione ENTER para voltar ao menu...")
        return

    pausa_animada("Processando dados")

    # Acumuladores usados nos cálculos (percorrendo o vetor com FOR)
    soma_temp = soma_energia = 0
    qtd_critico = qtd_alerta = qtd_normal = falhas_comunic = 0
    temp_maxima = historico[0]["temperatura"]

    for leitura in historico:                       # laço FOR sobre o vetor
        soma_temp += leitura["temperatura"]
        soma_energia += leitura["energia"]
        if leitura["temperatura"] > temp_maxima:
            temp_maxima = leitura["temperatura"]
        if leitura["comunicacao"] == 0:
            falhas_comunic += 1
        if leitura["status"] == "CRITICO":
            qtd_critico += 1
        elif leitura["status"] == "ALERTA":
            qtd_alerta += 1
        else:
            qtd_normal += 1

    total = len(historico)
    media_temp = soma_temp / total
    media_energia = soma_energia / total

    print(f"  Total de leituras .......: {total}")
    print(f"  Temperatura média .......: {media_temp:.1f} °C")
    print(f"  Temperatura máxima ......: {temp_maxima} °C")
    print(f"  Energia média ...........: {media_energia:.1f} %")
    print(f"  Falhas de comunicação ...: {falhas_comunic}")
    print(Cores.VERDE   + f"  Leituras NORMAIS ........: {qtd_normal}" + Cores.RESET)
    print(Cores.AMARELO + f"  Leituras em ALERTA ......: {qtd_alerta}" + Cores.RESET)
    print(Cores.VERMELHO+ f"  Leituras CRÍTICAS .......: {qtd_critico}" + Cores.RESET)

    # Conclusão geral baseada na proporção de problemas (condicional)
    print()
    if qtd_critico > 0:
        print(Cores.VERMELHO + Cores.NEGRITO +
              "  CONCLUSÃO: Missão apresentou condições CRÍTICAS!" + Cores.RESET)
    elif qtd_alerta > 0:
        print(Cores.AMARELO + Cores.NEGRITO +
              "  CONCLUSÃO: Missão com ALERTAS pontuais." + Cores.RESET)
    else:
        print(Cores.VERDE + Cores.NEGRITO +
              "  CONCLUSÃO: Missão operando dentro da normalidade." + Cores.RESET)

    input("\nPressione ENTER para voltar ao menu...")


def exibir_historico():
    """[5] Mostra o histórico completo das leituras (o vetor inteiro)."""
    limpar_tela()
    cabecalho("HISTÓRICO DE LEITURAS")
    if not historico:
        print(Cores.AMARELO + "Histórico vazio." + Cores.RESET)
        input("\nPressione ENTER para voltar ao menu...")
        return

    # Cabeçalho da tabela
    print(Cores.NEGRITO +
          f"  {'#':<3} {'Data/Hora':<20} {'Temp':>6} {'Energ':>6} {'Comunic':>9} {'Status':>9}" +
          Cores.RESET)
    print("  " + "-" * 56)

    for leitura in historico:                       # laço FOR sobre o vetor
        cor = cor_do_status(leitura["status"])
        comunic = "ATIVA" if leitura["comunicacao"] == 1 else "FALHA"
        print(cor +
              f"  {leitura['id']:<3} {leitura['momento']:<20} "
              f"{leitura['temperatura']:>5}° {leitura['energia']:>5}% "
              f"{comunic:>9} {leitura['status']:>9}" +
              Cores.RESET)

    input("\nPressione ENTER para voltar ao menu...")


def simulacao_continua():
    """[6] EXTRA: simula vários sensores em sequência automaticamente."""
    limpar_tela()
    cabecalho("SIMULAÇÃO CONTÍNUA DOS SENSORES")
    qtd = int(ler_numero("Quantas leituras deseja simular? [1 a 20]: ", 1, 20))

    for i in range(qtd):                            # laço FOR controlando a simulação
        temperatura = round(random.uniform(10, 110), 1)
        energia     = random.randint(0, 100)
        comunicacao = random.randint(0, 1)
        leitura = registrar_leitura(temperatura, energia, comunicacao)

        cor = cor_do_status(leitura["status"])
        comunic = "ATIVA" if comunicacao == 1 else "FALHA"
        print(cor +
              f"  [{i+1}/{qtd}] Temp {temperatura}°  | "
              f"Energia {energia}%  | Comunic {comunic}  | "
              f"{leitura['status']}" + Cores.RESET)
        time.sleep(0.4)                             # animação: leituras "ao vivo"

    print(Cores.VERDE + "\nSimulação concluída e registrada no histórico!" + Cores.RESET)
    input("\nPressione ENTER para voltar ao menu...")


# ====================================================================
# 5. MENU PRINCIPAL
# ====================================================================

def mostrar_menu():
    """Exibe as opções do menu interativo."""
    limpar_tela()
    cabecalho("SISTEMA DE MONITORAMENTO DE MISSÃO ESPACIAL")
    print(Cores.CIANO + f"   Leituras registradas: {len(historico)}" + Cores.RESET)
    print()
    print("   1 - Inserir dados (manual)")
    print("   2 - Simular dados (sensores automáticos)")
    print("   3 - Visualizar status atual")
    print("   4 - Executar análise geral")
    print("   5 - Histórico das leituras")
    print("   6 - Simulação contínua dos sensores")
    print("   0 - Encerrar sistema")
    print(Cores.AZUL + "-" * 56 + Cores.RESET)


def main():
    """Função principal: controla o laço do menu."""
    opcao = -1
    while opcao != 0:                  # laço WHILE principal do programa
        mostrar_menu()
        opcao_txt = input(Cores.BRANCO + "Escolha uma opção: " + Cores.RESET).strip()

        # Estrutura CONDICIONAL que direciona para cada funcionalidade
        if opcao_txt == "1":
            inserir_dados()
        elif opcao_txt == "2":
            simular_dados()
        elif opcao_txt == "3":
            visualizar_status()
        elif opcao_txt == "4":
            executar_analise()
        elif opcao_txt == "5":
            exibir_historico()
        elif opcao_txt == "6":
            simulacao_continua()
        elif opcao_txt == "0":
            opcao = 0
            pausa_animada("\nEncerrando o sistema")
            print(Cores.VERDE + "Sistema encerrado. Boa missão! 🚀" + Cores.RESET)
        else:
            print(Cores.VERMELHO + "Opção inválida! Tente novamente." + Cores.RESET)
            time.sleep(1)


# Ponto de entrada do programa
if __name__ == "__main__":
    main()

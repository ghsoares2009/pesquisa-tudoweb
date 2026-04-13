# Configuração da quantidade de entrevistas
# Altere para 50 quando for realizar a pesquisa real
TOTAL_ENTREVISTADOS = 50

# Inicialização dos contadores
qtd_excelente = 0
qtd_ruim = 0
qtd_bom = 0

print("--- Pesquisa de Satisfação: TudoWeb ---")

# Estrutura de repetição FOR para coletar os dados
for i in range(1, TOTAL_ENTREVISTADOS + 1):
    print(f"\nEntrevistado nº {i}")
    
    nome = input("Digite o seu nome: ")
    idade = int(input("Digite a sua idade: "))
    
    print("Opinião sobre o atendimento:")
    print("1: EXCELENTE | 2: BOM | 3: RUIM")
    opiniao = input("Sua resposta: ")

    # Estruturas de decisão para verificar a opinião
    if opiniao == '1':
        qtd_excelente += 1
    elif opiniao == '2':
        qtd_bom += 1
    elif opiniao == '3':
        qtd_ruim += 1
    else:
        print("Opção inválida! Esta resposta não será contabilizada.")

# Exibição dos resultados finais
print("\n" + "="*30)
print("      RESULTADO DA PESQUISA")
print("="*30)
print(f"Total de respostas EXCELENTE: {qtd_excelente}")
print(f"Total de respostas RUIM:      {qtd_ruim}")
print(f"Total de pessoas ouvidas:    {TOTAL_ENTREVISTADOS}")
print("="*30)
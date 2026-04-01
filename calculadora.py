import sys

# ==========================================
# MODO 1: CÓDIGO DE CORES DE RESISTORES
# ==========================================
def modo_1_cores():
    print("\n--- Modo 1: Código de Cores de Resistores ---")
    cores_valor = {"preto": 0, "marrom": 1, "vermelho": 2, "laranja": 3, "amarelo": 4, 
                   "verde": 5, "azul": 6, "violeta": 7, "cinza": 8, "branco": 9}
    
    cores_mult = {"preto": 1, "marrom": 10, "vermelho": 100, "laranja": 1000, 
                  "amarelo": 10000, "verde": 100000, "azul": 1000000, 
                  "violeta": 10000000, "cinza": 100000000, "branco": 1000000000, 
                  "dourado": 0.1, "prateado": 0.01}
    
    cores_tol = {"marrom": 1, "vermelho": 2, "verde": 0.5, "azul": 0.25, 
                 "violeta": 0.1, "cinza": 0.05, "dourado": 5, "prateado": 10}

    while True:
        qtd_faixas = input("O resistor tem 4 ou 5 faixas? (Digite 4 ou 5, ou 's' para sair): ").strip().lower()
        if qtd_faixas == 's': return
        if qtd_faixas not in ['4', '5']:
            print("Entrada inválida. Digite 4 ou 5.")
            continue
        
        try:
            faixa1 = input("Cor da Faixa 1 (Valor): ").strip().lower()
            faixa2 = input("Cor da Faixa 2 (Valor): ").strip().lower()
            
            valor_base_str = str(cores_valor[faixa1]) + str(cores_valor[faixa2])
            
            if qtd_faixas == '5':
                faixa3 = input("Cor da Faixa 3 (Valor): ").strip().lower()
                valor_base_str += str(cores_valor[faixa3])
            
            mult_cor = input("Cor do Multiplicador: ").strip().lower()
            tol_cor = input("Cor da Tolerância: ").strip().lower()

            valor_base = int(valor_base_str)
            multiplicador = cores_mult[mult_cor]
            tolerancia = cores_tol[tol_cor]

            resistencia = valor_base * multiplicador
            
            print(f"\nResultado: Resistência = {resistencia:,.2f} ohms ±{tolerancia}%")
            break
            
        except KeyError as e:
            print(f"Erro: Cor {e} não reconhecida ou não aplicável para esta faixa. Tente novamente.")

# ==========================================
# MODO 2: 1ª LEI DE OHM (R = V / I)
# ==========================================
def modo_2_ohm1():
    print("\n--- Modo 2: 1ª Lei de Ohm (R = V / I) ---")
    while True:
        try:
            v_str = input("Informe a Tensão em Volts (V) [ou 's' para sair]: ").strip().lower()
            if v_str == 's': return
            v = float(v_str)
            if v < 0:
                print("A tensão não pode ser negativa neste contexto. Tente novamente.")
                continue
                
            i_str = input("Informe a Corrente em Ampères (I): ").strip()
            i = float(i_str)
            if i <= 0:
                print("A corrente deve ser maior que zero (evitar divisão por zero).")
                continue
            
            r = v / i
            print(f"\nResultado: Resistência = {r:.2f} \u03A9")
            break
        except ValueError:
            print("Entrada inválida. Digite apenas números.")

# ==========================================
# MODO 3: CIRCUITOS EM SÉRIE E PARALELO
# ==========================================
def modo_3_serie_paralelo():
    print("\n--- Modo 3: Circuitos (Série / Paralelo) ---")
    while True:
        tipo = input("Escolha o tipo de circuito (1 - Série, 2 - Paralelo, 's' - sair): ").strip().lower()
        if tipo == 's': return
        if tipo not in ['1', '2']:
            print("Opção inválida.")
            continue
        
        try:
            n = int(input("Quantidade de resistores: "))
            if n <= 0: continue
            
            resistores = []
            for idx in range(n):
                r = float(input(f"Valor do Resistor R{idx+1} (em \u03A9): "))
                if r <= 0:
                    print("O resistor deve ter valor positivo.")
                    return
                resistores.append(r)
                
            v_fonte = float(input("Tensão da Fonte (em Volts): "))
            
            if tipo == '1': # Série
                r_total = sum(resistores)
                i_total = v_fonte / r_total
                print(f"\n--- Circuito em SÉRIE ---")
                print(f"Resistência Total (Rt): {r_total:.2f} \u03A9")
                print(f"Corrente Total (It): {i_total:.4f} A (Igual em todos os resistores)")
                for idx, r in enumerate(resistores):
                    v_queda = r * i_total
                    print(f"R{idx+1}: {r}\u03A9 | Queda de Tensão: {v_queda:.2f} V | Corrente: {i_total:.4f} A")
                    
            elif tipo == '2': # Paralelo
                r_total_inv = sum(1/r for r in resistores)
                r_total = 1 / r_total_inv
                i_total = v_fonte / r_total
                print(f"\n--- Circuito em PARALELO ---")
                print(f"Resistência Total (Rt): {r_total:.2f} \u03A9")
                print(f"Tensão Total (Vt): {v_fonte:.2f} V (Igual em todos os resistores)")
                print(f"Corrente Total (It): {i_total:.4f} A")
                for idx, r in enumerate(resistores):
                    i_resistor = v_fonte / r
                    print(f"R{idx+1}: {r}\u03A9 | Tensão: {v_fonte:.2f} V | Corrente no ramo: {i_resistor:.4f} A")
            break
            
        except ValueError:
            print("Entrada inválida. Digite apenas números.")

# ==========================================
# MODO 4: 2ª LEI DE OHM (R = ρ * L / A)
# ==========================================
def modo_4_ohm2():
    print("\n--- Modo 4: 2ª Lei de Ohm ---")
    materiais = {
        "1": ("Prata", 1.59e-8), "2": ("Cobre", 1.72e-8),
        "3": ("Ouro", 2.44e-8), "4": ("Alumínio", 2.82e-8),
        "5": ("Tungstênio", 5.60e-8), "6": ("Ferro", 1.00e-7),
        "7": ("Platina", 1.06e-7), "8": ("Nicromo", 1.10e-6),
        "9": ("Germânio", 4.60e-1), "10": ("Silício", 6.40e2)
    }
    
    while True:
        print("\nMateriais disponíveis:")
        for k, v in materiais.items():
            print(f"[{k}] {v[0]}")
        print("[11] Inserir resistividade manualmente")
        print("['s'] Sair")
        
        escolha = input("Escolha uma opção: ").strip().lower()
        if escolha == 's': return
        
        try:
            if escolha == '11':
                rho = float(input("Digite a resistividade (\u03C1) em \u03A9\u00B7m: "))
            elif escolha in materiais:
                rho = materiais[escolha][1]
                print(f"Material escolhido: {materiais[escolha][0]} (\u03C1 = {rho})")
            else:
                print("Opção inválida.")
                continue
                
            l = float(input("Comprimento do condutor (L) em metros: "))
            if l <= 0:
                print("O comprimento deve ser maior que zero.")
                continue
                
            a = float(input("Área da seção transversal (A) em m²: "))
            if a <= 0:
                print("A área deve ser maior que zero (evitar divisão por zero).")
                continue
                
            r = rho * l / a
            print(f"\nResultado: Resistência = {r:.6f} \u03A9")
            break
        except ValueError:
            print("Entrada inválida. Digite apenas números.")

# ==========================================
# MENU PRINCIPAL
# ==========================================
def menu_principal():
    while True:
        print("\n===========================================")
        print("    CALCULADORA DE CIRCUITOS ELÉTRICOS     ")
        print("===========================================")
        print("1. Modo 1: Código de Cores de Resistores")
        print("2. Modo 2: 1ª Lei de Ohm (R = V/I)")
        print("3. Modo 3: Circuitos Série e Paralelo")
        print("4. Modo 4: 2ª Lei de Ohm (R = \u03C1 * L / A)")
        print("0. Sair do Programa")
        
        opcao = input("\nEscolha um modo (0-4): ").strip()
        
        if opcao == '1':
            modo_1_cores()
        elif opcao == '2':
            modo_2_ohm1()
        elif opcao == '3':
            modo_3_serie_paralelo()
        elif opcao == '4':
            modo_4_ohm2()
        elif opcao == '0':
            print("Encerrando a calculadora. Até logo!")
            sys.exit()
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu_principal()

    
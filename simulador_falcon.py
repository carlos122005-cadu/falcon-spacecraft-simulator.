import math

# =====================================================================
# 1. RECEITA TÉCNICA DA NAVE FALCON (PARÂMETROS EDITÁVEIS)
# =====================================================================
massa_seca = 12000.0          # kg (estrutura, cabine, cerâmica, reator, 3 tripulantes)
combustivel_methalox = 65000.0 # kg (Metano + Oxigênio Líquido para fase atmosférica)
propelente_xenonio = 2000.0    # kg (Gás Xenônio para propulsão de plasma no espaço)

# Motor 1: Modo Atmosférico (Methalox)
empuxo_methalox = 1100000.0    # Newtons (1.1 MN - precisa vencer o peso total inicial!)
isp_methalox = 360.0           # segundos (Impulso Específico químico)

# Sistema de Purga de Carbono (4 Estágios)
tempo_purga = 8.0              # segundos de transição (motores desligados para limpeza)

# Motor 2: Modo Espacial (Plasma / Íons de Xenônio)
empuxo_plasma = 25.0           # Newtons (empuxo contínuo de alta eficiência no vácuo)
isp_plasma = 4500.0            # segundos (Impulso Específico de plasma)

# Aerodinâmica (Corpo Sustentador)
area_frontal = 18.0            # m² (área de seção transversal)
coef_arrasto = 0.28            # Cd (baixo arrasto supersônico)

# =====================================================================
# 2. CONSTANTES FÍSICAS DA TERRA
# =====================================================================
G = 6.67430e-11
MASSA_TERRA = 5.972e24
RAIO_TERRA = 6371000.0         # metros
G0 = 9.80665                   # m/s²

def gravidade_na_altitude(alt):
    return G * MASSA_TERRA / ((RAIO_TERRA + alt) ** 2)

def densidade_ar(alt):
    # Modelo exponencial simplificado da atmosfera terrestre
    if alt > 100000:
        return 0.0
    return 1.225 * math.exp(-alt / 8500.0)

# =====================================================================
# 3. MOTOR DE SIMULAÇÃO (PASSO A PASSO)
# =====================================================================
def simular_voo():
    dt = 0.5  # passo de tempo em segundos
    tempo = 0.0
    altitude = 0.0
    velocidade = 0.0
    delta_v_acumulado = 0.0

    m_quim = combustivel_methalox
    m_elet = propelente_xenonio
    fase = "1. DECOLAGEM QUÍMICA (METHALOX)"
    cronometro_purga = 0.0

    massa_total_inicial = massa_seca + m_quim + m_elet
    peso_inicial = massa_total_inicial * G0

    print("=== INICIANDO GÊMEO DIGITAL: NAVE FALCON ===")
    print(f"Massa Total na Decolagem: {massa_total_inicial:,.0f} kg")
    print(f"Empuxo Inicial vs Peso:   {empuxo_methalox:,.0f} N vs {peso_inicial:,.0f} N")

    if empuxo_methalox <= peso_inicial:
        print("\n[ALERTA CRÍTICO] Empuxo insuficiente! A Falcon é pesada demais para decolar.")
        print(f"Aumente o empuxo_methalox acima de {peso_inicial:,.0f} N ou reduza o combustível.")
        return

    print("Status: Empuxo positivo! Decolagem autorizada.\n")
    print(f"{'Tempo(s)':<10} | {'Altitude(km)':<13} | {'Vel(m/s)':<10} | {'Massa(kg)':<10} | {'Fase'}")
    print("-" * 75)

    # Simula até 15 minutos (900s) para ver a saída da atmosfera e início do plasma
    while tempo <= 900.0:
        massa_atual = massa_seca + m_quim + m_elet
        g = gravidade_na_altitude(altitude)
        rho = densidade_ar(altitude)

        # Cálculo do arrasto aerodinâmico
        arrasto = 0.5 * rho * (velocidade ** 2) * coef_arrasto * area_frontal

        # Controle das Fases do Motor Híbrido
        if m_quim > 0:
            fase = "1. QUÍMICO (METHALOX)"
            empuxo = empuxo_methalox
            fluxo_massa = empuxo / (isp_methalox * G0)
            consumo = min(m_quim, fluxo_massa * dt)
            m_quim -= consumo

        elif cronometro_purga < tempo_purga:
            fase = "2. PURGA DE CARBONO (4 ESTÁGIOS)"
            empuxo = 0.0
            cronometro_purga += dt

        elif m_elet > 0:
            fase = "3. PLASMA / XENÔNIO (VÁCUO)"
            empuxo = empuxo_plasma
            fluxo_massa = empuxo / (isp_plasma * G0)
            consumo = min(m_elet, fluxo_massa * dt)
            m_elet -= consumo

        else:
            fase = "4. VOO INERCIAL (SEM PROPELENTE)"
            empuxo = 0.0

        # Segunda Lei de Newton: F_resultante = Empuxo - Peso - Arrasto
        forca_resultante = empuxo - (massa_atual * g) - arrasto
        aceleracao = forca_resultante / massa_atual

        # Atualiza velocidade, altitude e Delta-V
        velocidade += aceleracao * dt
        altitude += velocidade * dt

        if empuxo > 0:
            delta_v_acumulado += (empuxo / massa_atual) * dt

        # Imprime telemetria a cada 20 segundos
        if int(tempo * 10) % 200 == 0:
            print(f"{tempo:<10.1f} | {altitude/1000:<13.2f} | {velocidade:<10.1f} | {massa_atual:<10.0f} | {fase}")

        # Verifica se caiu de volta no chão
        if altitude < 0 and tempo > 2.0:
            print("\n[FALHA NA MISSÃO] A nave perdeu sustentação e retornou ao solo.")
            break

        tempo += dt

    print("-" * 75)
    print("\n=== RELATÓRIO FINAL DE ENGENHARIA ===")
    print(f"Altitude Máxima Alcançada: {altitude/1000:,.2f} km (Linha de Kármán = 100 km)")
    print(f"Velocidade Final:          {velocidade:,.1f} m/s (Órbita Baixa = ~7.800 m/s)")
    print(f"Delta-V Total Gerado:      {delta_v_acumulado:,.1f} m/s")
    print(f"Xenônio Restante:          {m_elet:,.2f} kg (pronto para manobras espaciais)")

if __name__ == "__main__":
    simular_voo()
  

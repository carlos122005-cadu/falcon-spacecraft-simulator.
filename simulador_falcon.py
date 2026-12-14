import math

# =====================================================================
# 1. RECEITA TÉCNICA DA NAVE FALCON v2.0 (CALIBRADA PARA ÓRBITA)
# =====================================================================
massa_seca = 9500.0             # kg (estrutura leve de carbono, cabine, cerâmica, reator)
combustivel_methalox = 92000.0  # kg (Metano + LOX otimizado para inserção orbital)
propelente_xenonio = 1500.0     # kg (Gás Xenônio para manobras espaciais)

# Motor 1: Modo Atmosférico / Orbital (Methalox)
empuxo_methalox = 1550000.0     # Newtons (1.55 MN)
isp_methalox = 375.0            # segundos (Impulso Específico de alta eficiência)

# Sistema de Purga de Carbono (4 Estágios)
tempo_purga = 8.0               # segundos de transição (motores desligados para limpeza)

# Motor 2: Modo Espacial (Plasma / Íons de Xenônio)
empuxo_plasma = 25.0            # Newtons (empuxo contínuo no vácuo)
isp_plasma = 4500.0             # segundos (Impulso Específico de plasma)

# Aerodinâmica (Corpo Sustentador)
area_frontal = 16.0             # m²
coef_arrasto = 0.25             # Cd

# =====================================================================
# 2. CONSTANTES FÍSICAS DA TERRA
# =====================================================================
G = 6.67430e-11
MASSA_TERRA = 5.972e24
RAIO_TERRA = 6371000.0          # metros
G0 = 9.80665                    # m/s²

def gravidade_na_altitude(alt):
    return G * MASSA_TERRA / ((RAIO_TERRA + alt) ** 2)

def densidade_ar(alt):
    if alt > 100000:
        return 0.0
    return 1.225 * math.exp(-alt / 8500.0)

def angulo_inclinacao(alt):
    # Gravity Turn: 0 graus = vertical (para cima) | 90 graus = horizontal (órbita)
    if alt < 1500.0:
        return 0.0
    elif alt > 110000.0:
        return 90.0
    else:
        progresso = (alt - 1500.0) / (110000.0 - 1500.0)
        return 90.0 * (progresso ** 0.75)

# =====================================================================
# 3. MOTOR DE SIMULAÇÃO ORBITAL 2D (PASSO A PASSO)
# =====================================================================
def simular_voo_orbital():
    dt = 0.5
    tempo = 0.0
    altitude = 0.0
    vel_vertical = 0.0
    vel_horizontal = 0.0
    delta_v_acumulado = 0.0

    m_quim = combustivel_methalox
    m_elet = propelente_xenonio
    cronometro_purga = 0.0

    massa_total_inicial = massa_seca + m_quim + m_elet
    peso_inicial = massa_total_inicial * G0

    print("=== GÊMEO DIGITAL FALCON v2.0: SIMULAÇÃO DE INSERÇÃO ORBITAL ===")
    print(f"Massa Total na Decolagem: {massa_total_inicial:,.0f} kg")
    print(f"Empuxo Inicial vs Peso:   {empuxo_methalox:,.0f} N vs {peso_inicial:,.0f} N\n")

    if empuxo_methalox <= peso_inicial:
        print("[ALERTA] Empuxo insuficiente para decolagem!")
        return

    print(f"{'Tempo(s)':<9} | {'Alt(km)':<9} | {'V.Horiz(m/s)':<13} | {'V.Vert(m/s)':<12} | {'Ângulo':<7} | {'Fase'}")
    print("-" * 88)

    while tempo <= 900.0:
        massa_atual = massa_seca + m_quim + m_elet
        r_atual = RAIO_TERRA + altitude
        g = gravidade_na_altitude(altitude)
        rho = densidade_ar(altitude)

        vel_total = math.hypot(vel_vertical, vel_horizontal)
        arrasto = 0.5 * rho * (vel_total ** 2) * coef_arrasto * area_frontal

        # Ângulo da nave (0° vertical -> 90° horizontal)
        pitch_graus = angulo_inclinacao(altitude)
        pitch_rad = math.radians(pitch_graus)

        # Controle dos Motores Híbridos
        if m_quim > 0:
            fase = "1. METHALOX (ASCENSÃO)"
            empuxo = empuxo_methalox
            fluxo = empuxo / (isp_methalox * G0)
            m_quim -= min(m_quim, fluxo * dt)

        elif cronometro_purga < tempo_purga:
            fase = "2. PURGA 4 ESTÁGIOS"
            empuxo = 0.0
            cronometro_purga += dt

        elif m_elet > 0:
            fase = "3. PLASMA XENÔNIO (ÓRBITA)"
            empuxo = empuxo_plasma
            fluxo = empuxo / (isp_plasma * G0)
            m_elet -= min(m_elet, fluxo * dt)

        else:
            fase = "4. VOO INERCIAL"
            empuxo = 0.0

        # Decomposição de forças (Vertical e Horizontal)
        empuxo_vert = empuxo * math.cos(pitch_rad)
        empuxo_horiz = empuxo * math.sin(pitch_rad)

        arrasto_vert = arrasto * (vel_vertical / vel_total) if vel_total > 0 else 0.0
        arrasto_horiz = arrasto * (vel_horizontal / vel_total) if vel_total > 0 else 0.0

        # Aceleração centrífuga da órbita (o que impede a nave de cair quando ganha velocidade lateral)
        acel_centrifuga = (vel_horizontal ** 2) / r_atual

        acel_vert = ((empuxo_vert - arrasto_vert) / massa_atual) - g + acel_centrifuga
        acel_horiz = (empuxo_horiz - arrasto_horiz) / massa_atual

        vel_vertical += acel_vert * dt
        vel_horizontal += acel_horiz * dt
        altitude += vel_vertical * dt

        if empuxo > 0:
            delta_v_acumulado += (empuxo / massa_atual) * dt

        if int(tempo * 10) % 250 == 0:
            print(f"{tempo:<9.1f} | {altitude/1000:<9.2f} | {vel_horizontal:<13.1f} | {vel_vertical:<12.1f} | {pitch_graus:<6.1f}° | {fase}")

        if altitude < 0 and tempo > 2.0:
            print("\n[FALHA] A nave retornou ao solo antes de atingir velocidade orbital.")
            break

        tempo += dt

    vel_orbital_necessaria = math.sqrt(G * MASSA_TERRA / (RAIO_TERRA + max(0, altitude)))

    print("-" * 88)
    print("\n=== RELATÓRIO ORBITAL DA FALCON v2.0 ===")
    print(f"Altitude Final:             {altitude/1000:,.2f} km")
    print(f"Velocidade Horizontal:      {vel_horizontal:,.1f} m/s (Necessária para órbita: {vel_orbital_necessaria:,.1f} m/s)")
    print(f"Delta-V Total Gerado:       {delta_v_acumulado:,.1f} m/s")
    print(f"Xenônio Restante (Espaço):  {m_elet:,.2f} kg")

    if vel_horizontal >= vel_orbital_necessaria * 0.98 and altitude > 120000:
        print("\n[SUCESSO TOTAL] A FALCON ENTROU EM ÓRBITA ESTÁVEL! Livre para operar com plasma.")
    else:
        print("\n[AJUSTE NECESSÁRIO] Ainda falta velocidade horizontal para fechar a órbita.")

if __name__ == "__main__":
    simular_voo_orbital()
        

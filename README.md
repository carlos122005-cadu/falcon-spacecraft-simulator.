# 🚀 Projeto FALCON v2.0 — Nave Espacial Híbrida VTOL

**Autor:** Carlos Eduardo Coelho  
**Status:** Especificação de Sistema (Fase A) & Gêmeo Digital de Propulsão (Fase B)

---

## 📌 Visão Geral do Conceito
A **Falcon** é um veículo aeroespacial compacto projetado para operar em regime híbrido: decolagem e pouso vertical (VTOL) na atmosfera terrestre, escape orbital e cruzeiro de alta eficiência no espaço profundo, eliminando o peso morto de duas arquiteturas de motores separadas.

---

## 1. Arquitetura Estrutural e Aerodinâmica
* **Formato:** Corpo Sustentador (*Lifting Body*) com asa em delta integrada à fuselagem (*Blended Wing Body*) para maximizar o volume interno de tanques/cabine e distribuir o calor na reentrada atmosférica.
* **Dimensões de Referência (Escala Compacta):** ~14 a 16 metros de comprimento | ~9 metros de envergadura.
* **Proteção Térmica Externa:** Escudo térmico ablativo/cerâmico na superfície inferior e bordos de ataque reforçados com compostos de carbono-carbono.
* **Controle de Atitude e Pouso (VTOL):**
  * **Atmosfera / Pouso:** Vetorização fluídica de empuxo na saída principal do motor (injeção secundária de nitrogênio frio no bocal) combinada com superfícies aerodinâmicas nas asas e propulsores de gás frio (RCS) nas pontas para estabilização fina.
  * **Vácuo:** Propulsores RCS a gás frio (nitrogênio) para manobras de acoplagem e controle de orientação.

---

## 2. Módulo de Tripulação e Suporte à Vida (ECLSS) — *Seção Dianteira*
* **Capacidade e Autonomia:** 3 tripulantes para missões de **7 a 14 dias**.
* **Cockpit:** Configuração em ponta de flecha (Piloto, Engenheiro de Propulsão e Técnico de Fluidos) integrada a um sistema de gerenciamento automatizado por voz (*Falcon AI*).
* **Habitação e Higiene:**
  * Módulo cilíndrico pressurizado logo atrás do cockpit com estações de descanso presas às paredes (aproveitamento 360° em microgravidade).
  * Sanitário espacial de sucção a vácuo (separação de resíduos líquidos e sólidos por fluxo de ar).
* **Escudo de Água e Reciclagem:**
  * Os tanques de água potável e de reuso envolvem a parede externa da cabine, atuando simultaneamente como **blindagem contra radiação cósmica**.
  * Sistema de ciclo fechado que recupera >90% da umidade da cabine e da urina, reduzindo drasticamente a massa inicial de água transportada.

---

## 3. Armazenamento de Propelentes — *Seção Central (Centro de Gravidade)*
* **Tanques Criogênicos Principais:** Tanques estruturais de fibra de carbono para **Metano Líquido (LCH₄)** e **Oxigênio Líquido (LOX)** posicionados no centro exato da nave para evitar deslocamento do centro de massa durante a queima.
* **Tanque de Propelente Elétrico:** Tanque esférico de alta pressão com **Gás Xenônio** (ou Argônio) alojado no espaço intersticial entre os tanques principais.

---

## 4. Sistema de Propulsão Híbrida (Dual-Mode) — *Seção Traseira*
* **Fase 1 — Modo Atmosférico (Alto Empuxo):** Combustão química de Methalox para decolagem vertical (VTOL), subida supersônica e escape atmosférico.
* **Fase 2 — Modo Espacial (Altíssima Eficiência):** Propulsão eletrostática de íons/plasma acelerando Xenônio através de um bocal magnético ativo (bobinas supercondutoras externas).
* **Fonte de Energia:** Microrreator nuclear de fissão compacto (ou células de combustível de alta densidade energética) isolado por blindagem térmica/radiológica logo à frente da baía do motor.
* **Núcleo Térmico:** Câmara de expansão interna revestida com cerâmica de ultra-alta temperatura (**Carboneto de Tântalo-Háfnio — Ta₄HfC₅**, resistente a ~3.900 °C) e eletrodos de tungstênio protegidos por janelas mecânicas retráteis durante a fase química.

---

## 5. Sistemas de Fluidos e Mitigação de Riscos (Núcleo Mecânico)
* **Sistema de Purga de Carbono em 4 Estágios (Transição Química → Elétrica):**
  1. Jato ciclônico de gás Nitrogênio em alta pressão para remover resíduos soltos.
  2. Filtração por impacto em malha de tungstênio.
  3. Microfiltração em metal poroso de titânio sinterizado.
  4. Pulso magnético breve para expelir partículas ionizáveis de fuligem antes da exposição dos eletrodos.
* **Isolamento de Vibração Adaptativo:** A câmara cerâmica (`Ta₄HfC₅`) é suspensa dentro da carcaça metálica por um berço preenchido com **Fluido Magnetorreológico (MR) baseado em Líquidos Iônicos** (pressão de vapor próxima de zero, evitando evaporação no vácuo). Um campo eletromagnético ajusta a rigidez do fluido em milissegundos para absorver as vibrações severas da decolagem química.

---

## 💻 Como Executar o Simulador (Gêmeo Digital)
Este repositório contém o script `simulador_falcon.py`, que modela a física de decolagem vertical, consumo de massa, purga de carbono e transição para o motor de plasma:

```bash
python simulador_falcon.py
```

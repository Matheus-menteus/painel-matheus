import streamlit as st
import json
import os

# 1. Funções para ler e salvar o seu "banco de dados" (.json)
ARQUIVO = 'calendario_matheus.json'

def carregar_dados():
    with open(ARQUIVO, 'r', encoding='utf-8') as f:
        return json.load(f)

def salvar_dados(dados):
    with open(ARQUIVO, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4)

# Carrega os dados na tela
dados = carregar_dados()

# Garante que as novas chaves existam no JSON
if 'estatisticas' not in dados:
    dados['estatisticas'] = {"treinos_feitos": 0, "meta_treinos": 270}
if 'resultados' not in dados:
    dados['resultados'] = []

# --- INÍCIO DA INTERFACE VISUAL ---

st.title("⚓ Centro de Comando - Matheus")
st.markdown("---")

# Seção 1: Controle de Treinos
st.header("🏊‍♂️🚴‍♂️🏃‍♂️ Meta de Treinos")
col1, col2 = st.columns(2)
col1.metric("Treinos Concluídos", f"{dados['estatisticas']['treinos_feitos']} / {dados['estatisticas']['meta_treinos']}")

if col2.button("➕ Registrar Treino de Hoje"):
    dados['estatisticas']['treinos_feitos'] += 1
    salvar_dados(dados)
    st.success("Treino registrado! O asfalto agradece.")
    st.rerun() # Atualiza a tela

st.markdown("---")

# Seção 2: Resultados de Prova
st.header("🏁 Histórico de Provas")
nova_prova = st.text_input("Nome da Prova (ex: Internacional de Santos)")
novo_tempo = st.text_input("Seu Tempo (ex: 1h15m)")

if st.button("💾 Salvar Resultado"):
    if nova_prova and novo_tempo:
        dados['resultados'].append({"prova": nova_prova, "tempo": novo_tempo})
        salvar_dados(dados)
        st.success(f"Resultado de {nova_prova} salvo com sucesso!")
        st.rerun()
    else:
        st.warning("Preencha o nome e o tempo da prova.")

# Mostra os resultados salvos
for res in dados['resultados']:
    st.write(f"🏆 **{res['prova']}** - Tempo: {res['tempo']}")

st.markdown("---")

# Seção 3: Agenda ESAMC
st.header("🎓 Aulas de RI e Comex")

# Dicionário rápido para traduzir os dias
traducao_dias = {
    "Monday": "Segunda-feira",
    "Tuesday": "Terça-feira",
    "Wednesday": "Quarta-feira",
    "Thursday": "Quinta-feira",
    "Friday": "Sexta-feira"
}

# Passa por cada dia da semana e cria uma lista bonita
for dia_en, lista_aulas in dados['faculdade']['grade_horaria'].items():
    dia_pt = traducao_dias.get(dia_en, dia_en) # Traduz o dia
    st.markdown(f"**{dia_pt}**") # Coloca o dia em negrito
    for aula in lista_aulas:
        st.markdown(f"- {aula}") # Cria a bolinha da lista para cada aula
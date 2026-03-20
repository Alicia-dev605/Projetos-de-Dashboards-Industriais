# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Predição de Falhas", page_icon=":warning:")

st.title("Monitoramento de Ativos Industriais :factory:")
st.write("Simulação de telemetria para prevenção de quebras.")

# Barra lateral para configurações
st.sidebar.header("Configurações dos Sensores")
limite_temp = st.sidebar.slider("Limite de Temperatura Crítica (°C)", 50, 100, 80)

# Gerando dados simulados
st.subheader("Dados em Tempo Real")
col1, col2, col3 = st.columns(3)

temp_atual = np.random.randint(60, 95)
vibracao = round(np.random.uniform(1.2, 5.5), 2)

with col1:
    st.metric("Temperatura", f"{temp_atual}°C", delta=f"{temp_atual - 75}°C")
with col2:
    st.metric("Vibração (mm/s)", vibracao)
with col3:
    status = "Crítico" if temp_atual > limite_temp else "Normal"
    st.metric("Status do Equipamento", status)

# Alerta de Quebra Iminente
if temp_atual > limite_temp:
    st.error(f"⚠️ ATENÇÃO: Risco alto de quebra na Prensa A! Temperatura ({temp_atual}°C) acima do limite.")
else:
    st.success("✅ Máquina operando dentro dos parâmetros de segurança.")

# Gráfico de histórico simulado
st.subheader("Histórico de Temperatura (Últimas 24h)")
dados_historicos = pd.DataFrame(
    np.random.randint(65, 85, size=(24, 1)),
    columns=['Temperatura']
)
st.line_chart(dados_historicos)

st.info("Dica: Altere o limite na barra lateral para ver o alerta mudar de cor.")
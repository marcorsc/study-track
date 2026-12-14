import streamlit as st
import random

st.title("SecretFriend — Sorteo do amigo invisible")

st.write("Introduce os participantes para realizar o sorteo do amigo invisible.")

# Número de participantes
num_participantes = st.number_input(
    "Número de participantes:",
    min_value=2,
    max_value=50,
    value=3,
    step=1
)

# Introducir os nomes
nomes = []

st.subheader("Participantes")

for i in range(num_participantes):
    nome = st.text_input(
        f"Nome do participante {i + 1}:",
        key=f"nome_{i}"
    )
    nomes.append(nome.strip())

# Botón para realizar o sorteo
if st.button("Realizar sorteo"):

    # Comprobar nomes baleiros
    if any(nome == "" for nome in nomes):
        st.error("Todos os participantes deben introducir o seu nome.")

    # Comprobar nomes repetidos
    elif len(nomes) != len(set(nome.lower() for nome in nomes)):
        st.error("Non pode haber nomes repetidos.")

    else:
        # Desordenar os nomes aleatoriamente
        random.shuffle(nomes)

        # Realizar as asignacións
        st.subheader("Resultado do sorteo")

        for i in range(len(nomes)):
            amigo = nomes[(i + 1) % len(nomes)]
            st.write(f"**{nomes[i]}** regálalle a **{amigo}**")

        st.success("Sorteo realizado correctamente!")

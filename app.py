
import streamlit as st
import pandas as pd

# Configuración da páxina
st.set_page_config(
    page_title="StudyTrack",
)

# Gardar os datos na sesión
if "tarefas" not in st.session_state:
    st.session_state.tarefas = []

st.title("📚 StudyTrack")
st.subheader("Organiza o teu estudo e controla o teu progreso")

st.divider()

# Engadir tarefas
st.header("Engadir unha tarefa")

with st.form("formulario_tarefa"):
    materia = st.text_input("Nome da materia")
    tarefa = st.text_input("Nome da tarefa")
    tempo = st.number_input(
        "Tempo estimado (minutos)",
        min_value=1,
        value=30
    )

    engadir = st.form_submit_button("Engadir tarefa")

    if engadir:
        if materia.strip() and tarefa.strip():
            st.session_state.tarefas.append({
                "Materia": materia,
                "Tarefa": tarefa,
                "Tempo": tempo,
                "Completada": False
            })
            st.success("Tarefa engadida correctamente!")
        else:
            st.warning("Debes introducir a materia e a tarefa.")

st.divider()

# Mostrar tarefas
st.header("📝 As miñas tarefas")

if st.session_state.tarefas:

    for i, t in enumerate(st.session_state.tarefas):
        col1, col2, col3 = st.columns([3, 2, 1])

        with col1:
            st.write(f"**{t['Materia']}**")
            st.write(t["Tarefa"])

        with col2:
            st.write(f"⏱️ {t['Tempo']} minutos")

        with col3:
            key = f"tarefa_{i}"

            if key not in st.session_state:
                st.session_state[key] = t["Completada"]
    
            completada = st.checkbox(
                "Completada",
                key=key
            )

            if completada and not t["Completada"]:
                st.balloons()

            st.session_state.tarefas[i]["Completada"] = completada

    st.divider()

    # Cálculos
    total_tarefas = len(st.session_state.tarefas)

    tarefas_completadas = sum(
        1 for t in st.session_state.tarefas
        if t["Completada"]
    )

    tempo_total = sum(
        t["Tempo"] for t in st.session_state.tarefas
    )

    tempo_completado = sum(
        t["Tempo"] for t in st.session_state.tarefas
        if t["Completada"]
    )

    porcentaxe = (tarefas_completadas / total_tarefas) * 100

    # Estatísticas
    st.header("📊 O meu progreso")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total de tarefas", total_tarefas)
    col2.metric("Completadas", tarefas_completadas)
    col3.metric("Progreso", f"{porcentaxe:.1f}%")

    st.progress(porcentaxe / 100)

    st.write(f"**Tempo total planificado:** {tempo_total} minutos")
    st.write(f"**Tempo das tarefas completadas:** {tempo_completado} minutos")

    # Gráfico por estado
    st.subheader("Estado das tarefas")

    datos_estado = pd.DataFrame({
        "Estado": ["Completadas", "Pendentes"],
        "Número": [
            tarefas_completadas,
            total_tarefas - tarefas_completadas
        ]
    })

    st.bar_chart(
        datos_estado,
        x="Estado",
        y="Número",
        color="Estado"
    )

    # Eliminar tarefas
    st.divider()
    st.header("🗑️ Eliminar tarefas")

    opcion = st.selectbox(
        "Escolle unha tarefa para eliminar",
        range(len(st.session_state.tarefas)),
        format_func=lambda i: (
            st.session_state.tarefas[i]["Tarefa"]
        )
    )

    if st.button("Eliminar tarefa"):
        st.session_state.tarefas.pop(opcion)
        st.rerun()

else:
    st.info("Aínda non tes tarefas. Engade a primeira para comezar!")

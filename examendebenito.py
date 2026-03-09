import streamlit as st

preguntas = [
    {"texto": "¿Cuál es la capital de España?",
     "opciones": ["", "Madrid", "Barcelona", "Sevilla"],
     "correcta": "Madrid"},

    {"texto": "¿Cuántos continentes hay?",
     "opciones": ["", "5", "6", "7"],
     "correcta": "6"},

    {"texto": "¿Quién pintó la Mona Lisa?",
     "opciones": ["", "Van Gogh", "Picasso", "Leonardo da Vinci"],
     "correcta": "Leonardo da Vinci"},

    {"texto": "¿Cuál es el planeta más grande del sistema solar?",
     "opciones": ["", "Tierra", "Júpiter", "Marte"],
     "correcta": "Júpiter"},

    {"texto": "¿Cuántos días tiene una semana?",
     "opciones": ["", "5", "7", "10"],
     "correcta": "7"},

    {"texto": "¿Cuál es el océano más grande?",
     "opciones": ["", "Atlántico", "Índico", "Pacífico"],
     "correcta": "Pacífico"},

    {"texto": "¿En qué país están las pirámides de Giza?",
     "opciones": ["", "México", "Egipto", "Perú"],
     "correcta": "Egipto"},

    {"texto": "¿Cuántos lados tiene un triángulo?",
     "opciones": ["", "3", "4", "5"],
     "correcta": "3"},

    {"texto": "¿Cuál es el animal más grande del planeta?",
     "opciones": ["", "Elefante", "Ballena azul", "Tiburón"],
     "correcta": "Ballena azul"}
]

st.title("📝 Examen de Cultura General")
st.write("Responde las preguntas y pulsa el botón para ver tu nota.")

with st.form("formulario"):

    respuestas = []

    for p in preguntas:
        st.subheader(p["texto"])
        r = st.radio("Elige una opción:", p["opciones"], key=p["texto"])
        respuestas.append(r)
        st.write("---")

    enviar = st.form_submit_button("Entregar examen")

if enviar:

    aciertos = 0
    fallos = 0
    informe = ""

    for i in range(len(preguntas)):

        if respuestas[i] == "":
            informe += f"- Pregunta {i+1}: sin responder\n"

        elif respuestas[i] == preguntas[i]["correcta"]:
            aciertos += 1
            informe += f"- Pregunta {i+1}: correcta ✅\n"

        else:
            fallos += 1
            informe += f"- Pregunta {i+1}: incorrecta ❌ (correcta: {preguntas[i]['correcta']})\n"


    puntuacion = aciertos - (fallos * 0.25)

    if puntuacion < 0:
        puntuacion = 0

    nota = (puntuacion / len(preguntas)) * 10
    nota = round(nota, 2)

    tab1, tab2 = st.tabs(["Resultado", "Informe"])

    with tab1:

        st.header(f"Nota final: {nota} / 10")

        if nota < 2:
            st.error("Muy insuficiente")
        elif nota < 5:
            st.warning("Insuficiente")
        elif nota < 6:
            st.info("Suficiente")
            st.balloons()
        elif nota < 7:
            st.success("Bien")
            st.balloons()
        elif nota < 9:
            st.success("Notable")
            st.snow()
        elif nota < 10:
            st.success("Sobresaliente")
            st.snow()
        else:
            st.success("Excelente")
            st.balloons()
    with tab2:

        st.subheader("Informe del examen")
        st.markdown(informe)

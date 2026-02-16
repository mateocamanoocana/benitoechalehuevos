import streamlit as st

st.title("The price calculator")


# Inputs
precio_original = st.number_input(
    "💰 Precio Original (€)",
    min_value=0.0,
    step=0.5
)

descuento = st.slider(
    "🏷️ Descuento (%)",
    min_value=0,
    max_value=100,
    value=0
)

# Cálculos
ahorro = precio_original * (descuento / 100)
precio_final = precio_original - ahorro

# Resultados
st.metric(
    label="💶 Precio Final",
    value=f"{precio_final:.2f} €"
)

st.success(f"💚 Te ahorras {ahorro:.2f} €")

# Bonus
if descuento > 50:
    st.warning("🔥 ¡Menudo Chollo!")
    st.ballons()

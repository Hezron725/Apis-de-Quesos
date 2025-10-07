import streamlit as st

st.title("🧀 API de Quesos del Mundo")

quesos = [
    "Cheddar", "Gouda", "Mozzarella", "Parmesano", "Brie", "Camembert", 
    "Roquefort", "Manchego", "Feta", "Emmental", "Provolone", "Ricotta",
    "Cottage", "Gruyère", "Edam", "Monterey Jack", "Blue Cheese", "Queso fresco",
    "Queso de cabra", "Queso panela", "Asadero", "Halloumi", "Mascarpone", "Muenster"
]

st.subheader("Lista de Quesos Disponibles")
for q in quesos:
    st.write(f"- {q}")

st.success(f"Total de quesos registrados por ahora: {len(quesos)}")

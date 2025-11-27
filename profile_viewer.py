import streamlit as st
from beem import Hive
from beem.account import Account
import json

# Conectar a un nodo de Hive
h = Hive(node=["https://api.hive.blog"])

st.write("# Visor de Perfiles de Hive")

def get_account_info(username):
    # Crear una instancia de Account
    account = Account(username, blockchain_instance=h)

    # Obtener la metadata de la cuenta
    account_profile = json.loads(account["posting_json_metadata"])

    # Obtener la foto de perfil de la cuenta
    account_photo = account_profile["profile"]["profile_image"]
    
    return account, account_profile, account_photo

col1, col2 = st.columns([3, 1])
col3, col4 = st.columns([1, 3])

with col1:
    # Obtener información de la cuenta
    username = st.text_input("Ingrese el nombre de la cuenta")

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    search_button = st.button(label="Buscar", type="primary", use_container_width=True)

# Ejecutar la función cuando se hace clic en el botón
if search_button and username:
    
    # Obtener información de la cuenta
    account, account_profile, account_photo = get_account_info(username)
    
    # Mostrar la foto de perfil de la cuenta
    st.image(account_photo, width=150)
    
    # Mostrar la información de la cuenta
    st.write(account)
    
    # Mostrar la información de la cuenta
    with col3:
        st.write(f"Nombre: {account['name']}")
    
    with col4:
        st.write(f"Memo key: {account['memo_key']}")
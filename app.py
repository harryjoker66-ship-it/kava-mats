import streamlit as st
import pandas as pd

# Ρύθμιση σελίδας
st.set_page_config(page_title="Κάβα Mats - Σύστημα Αποθήκης", layout="wide")
st.title("🍷 Κάβα Mats: Διαχείριση & Ταμείο")

# Αρχικοποίηση δεδομένων (Σε πραγματική χρήση εδώ θα συνδεθεί βάση δεδομένων)
if 'inventory' not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"Προϊόν": "Κρασί Κόκκινο", "Κατηγορία": "Ποτά", "Τιμή": 12.0, "Απόθεμα": 50, "Μονάδα": "Τεμάχια"},
        {"Προϊόν": "Φιστίκια Αιγίνης", "Κατηγορία": "Ξηροί Καρποί", "Τιμή": 18.0, "Απόθεμα": 10.5, "Μονάδα": "Κιλά"}
    ])

if 'sales' not in st.session_state:
    st.session_state.sales = []

tab1, tab2, tab3 = st.tabs(["🛒 Ταμείο", "📦 Αποθήκη", "📊 Αναφορές"])

with tab1:
    st.header("Νέα Πώληση")
    selected_prod = st.selectbox("Επιλέξτε Προϊόν", st.session_state.inventory["Προϊόν"])
    row = st.session_state.inventory[st.session_state.inventory["Προϊόν"] == selected_prod].iloc[0]
    
    amount = st.number_input(f"Ποσότητα ({row['Μονάδα']})", min_value=0.1 if row['Μονάδα']=="Κιλά" else 1.0, step=0.1)
    
    if st.button("Ολοκλήρωση Πώλησης"):
        if row['Απόθεμα'] >= amount:
            # Μείωση αποθέματος
            idx = st.session_state.inventory.index[st.session_state.inventory["Προϊόν"] == selected_prod][0]
            st.session_state.inventory.at[idx, 'Απόθεμα'] -= amount
            # Καταγραφή πώλησης
            st.session_state.sales.append({"Προϊόν": selected_prod, "Σύνολο": amount * row['Τιμή']})
            st.success(f"Η πώληση ολοκληρώθηκε! Σύνολο: {amount * row['Τιμή']}€")
        else:
            st.error("Δεν υπάρχει αρκετό απόθεμα!")

with tab2:
    st.header("Κατάσταση Αποθήκης")
    st.dataframe(st.session_state.inventory, use_container_width=True)
    
    st.subheader("Προσθήκη Νέου Είδους")
    with st.form("add_form"):
        name = st.text_input("Όνομα Προϊόντος")
        cat = st.selectbox("Κατηγορία", ["Ποτά", "Κρασιά", "Ξηροί Καρποί", "Άλλο"])
        price = st.number_input("Τιμή Μονάδος", min_value=0.0)
        stock = st.number_input("Αρχικό Απόθεμα", min_value=0.0)
        unit = st.radio("Μονάδα Μέτρησης", ["Τεμάχια", "Κιλά"])
        if st.form_submit_button("Προσθήκη στην Αποθήκη"):
            new_data = {"Προϊόν": name, "Κατηγορία": cat, "Τιμή": price, "Απόθεμα": stock, "Μονάδα": unit}
            st.session_state.inventory = pd.concat([st.session_state.inventory, pd.DataFrame([new_data])], ignore_index=True)
            st.rerun()

with tab3:
    st.header("Στατιστικά Πωλήσεων")
    if st.session_state.sales:
        sales_df = pd.DataFrame(st.session_state.sales)
        st.write(f"Συνολικά Έσοδα: **{sales_df['Σύνολο'].sum():.2f}€**")
        st.table(sales_df)
    else:
        st.info("Δεν έχουν γίνει πωλήσεις ακόμα.")

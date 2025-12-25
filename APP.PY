import streamlit as st
import pandas as pd
import mysql.connector as sqltor

# ---------- DATABASE CONNECTION ----------
def get_connection():
    return sqltor.connect(
        host='localhost',
        user='root',
        passwd='dk3006',
        database='Railways'
    )

# ---------- HELPER FUNCTIONS ----------
def fetch_data(query, columns):
    con = get_connection()
    c = con.cursor()
    c.execute(query)
    data = c.fetchall()
    con.close()
    return pd.DataFrame(data, columns=columns)

def run_query(query, values=None):
    con = get_connection()
    c = con.cursor()
    c.execute(query, values)
    con.commit()
    con.close()

# ---------- UI ----------
st.set_page_config(page_title="Railway Management System", layout="wide")

st.markdown("""
    <h1 style='text-align:center; color:#2E86C1;'>🚉 RAILWAY MANAGEMENT SYSTEM</h1>
""", unsafe_allow_html=True)

menu = st.sidebar.selectbox(
    "Select an Operation",
    [
        "Display Train Details", "Add Train", "Remove Train", "Update Train",
        "Display Employee Details", "Add Employee", "Update Employee",
        "Display Passenger Details", "Add Passenger",
        "Issue Ticket", "Cancel Ticket"
    ]
)

# ---------- TRAIN MANAGEMENT ----------
if menu == "Display Train Details":
    st.subheader("🚆 Train Details")
    df = fetch_data("SELECT * FROM TrainDetails", ['TName', 'TNo', 'StartLocation', 'EndLocation', 'Classes'])
    st.dataframe(df)

elif menu == "Add Train":
    st.subheader("➕ Add Train Details")
    with st.form("add_train"):
        t = st.text_input("Train Name")
        tn = st.number_input("Train Number", min_value=0)
        s = st.text_input("Start Location")
        sl = st.text_input("End Location")
        c1 = st.text_input("Classes Available")
        submit = st.form_submit_button("Add Train")
    if submit:
        run_query("INSERT INTO TrainDetails VALUES (%s,%s,%s,%s,%s)", (t, tn, s, sl, c1))
        st.success("Train added successfully!")

elif menu == "Remove Train":
    st.subheader("🗑 Remove Train Details")
    tno = st.number_input("Enter Train Number to Delete", min_value=0)
    if st.button("Delete Train"):
        run_query("DELETE FROM TrainDetails WHERE TNo=%s", (tno,))
        st.success("Train deleted successfully!")

elif menu == "Update Train":
    st.subheader("🛠 Update Train Details")
    tno = st.number_input("Enter Train Number to Update", min_value=0)
    field = st.selectbox("Select Field to Update", ["TName", "StartLocation", "EndLocation", "Classes"])
    new_value = st.text_input(f"Enter New Value for {field}")
    if st.button("Update Train"):
        run_query(f"UPDATE TrainDetails SET {field}=%s WHERE TNo=%s", (new_value, tno))
        st.success("Train updated successfully!")

# ---------- EMPLOYEE MANAGEMENT ----------
elif menu == "Display Employee Details":
    st.subheader("👨‍💼 Employee Details")
    df = fetch_data("SELECT * FROM Employees", ['EMPId', 'EMPName', 'DOB', 'HireDate', 'Salary', 'Address'])
    st.dataframe(df)

elif menu == "Add Employee":
    st.subheader("➕ Add Employee Details")
    with st.form("add_employee"):
        ei = st.number_input("Employee ID", min_value=0)
        en = st.text_input("Employee Name")
        dob = st.date_input("Date of Birth")
        hd = st.date_input("Hire Date")
        s = st.number_input("Salary", min_value=0)
        ad = st.text_input("Address")
        submit = st.form_submit_button("Add Employee")
    if submit:
        run_query("INSERT INTO Employees VALUES (%s,%s,%s,%s,%s,%s)", (ei, en, dob, hd, s, ad))
        st.success("Employee added successfully!")

elif menu == "Update Employee":
    st.subheader("🛠 Update Employee Details")
    ei = st.number_input("Enter Employee ID to Update", min_value=0)
    en = st.text_input("Employee Name")
    dob = st.date_input("Date of Birth")
    hd = st.date_input("Hire Date")
    s = st.number_input("Salary", min_value=0)
    ad = st.text_input("Address")
    if st.button("Update Employee"):
        run_query("""UPDATE Employees 
                     SET EMPName=%s, DOB=%s, HireDate=%s, Salary=%s, Address=%s 
                     WHERE EMPId=%s""", (en, dob, hd, s, ad, ei))
        st.success("Employee updated successfully!")

# ---------- PASSENGER MANAGEMENT ----------
elif menu == "Display Passenger Details":
    st.subheader("🧳 Passenger Details")
    df = fetch_data("SELECT * FROM Passenger", ['PNo', 'PName', 'Age', 'TNo', 'Amount', 'PNRNo'])
    st.dataframe(df)

elif menu == "Add Passenger":
    st.subheader("➕ Add Passenger Details")
    with st.form("add_passenger"):
        pno = st.number_input("Passenger Number", min_value=0)
        pn = st.text_input("Passenger Name")
        age = st.number_input("Age", min_value=0)
        tno = st.number_input("Train Number", min_value=0)
        amt = st.number_input("Amount", min_value=0)
        pnr = st.number_input("PNR Number", min_value=0)
        submit = st.form_submit_button("Add Passenger")
    if submit:
        run_query("INSERT INTO Passenger VALUES (%s,%s,%s,%s,%s,%s)", (pno, pn, age, tno, amt, pnr))
        st.success("Passenger added successfully!")

# ---------- TICKET MANAGEMENT ----------
elif menu == "Issue Ticket":
    st.subheader("🎟 Issue Ticket")
    with st.form("issue_ticket"):
        pno = st.number_input("Passenger Number", min_value=0)
        pn = st.text_input("Passenger Name")
        age = st.number_input("Age", min_value=0)
        tno = st.number_input("Train Number", min_value=0)
        amt = st.number_input("Amount", min_value=0)
        pnr = st.number_input("PNR Number", min_value=0)
        submit = st.form_submit_button("Issue Ticket")
    if submit:
        run_query("INSERT INTO Passenger VALUES (%s,%s,%s,%s,%s,%s)", (pno, pn, age, tno, amt, pnr))
        st.success("Ticket issued successfully!")

elif menu == "Cancel Ticket":
    st.subheader("❌ Cancel Ticket")
    pno = st.number_input("Enter Passenger Number to Cancel", min_value=0)
    if st.button("Cancel Ticket"):
        run_query("DELETE FROM Passenger WHERE PNo=%s", (pno,))
        st.success("Ticket cancelled successfully!")

import streamlit as st
import requests
import pandas as pd
import altair as alt
import io

# Define the Flask API endpoint
API_URL = "http://127.0.0.1:5000/employees"

# Simple assistant helper for HR guidance
def get_assistant_response(prompt: str, current_section: str) -> str:
    prompt_lower = prompt.strip().lower()
    if not prompt_lower:
        return "Hi! Ask me anything about managing employees, like adding, updating, deleting, or viewing employee records."
    if "add" in prompt_lower and "employee" in prompt_lower:
        return "To add a new employee, choose the 'Add Employee' section and fill in the full name, department, role, and salary. Then click Add Employee."
    if "update" in prompt_lower or "edit" in prompt_lower:
        return "Use 'Update Employee', enter the employee ID, fetch details, update the fields, and submit the form."
    if "delete" in prompt_lower or "remove" in prompt_lower:
        return "Go to 'Delete Employee', enter the employee ID, and click Delete Employee to remove them from the system."
    if "view" in prompt_lower or "list" in prompt_lower or "roster" in prompt_lower:
        return "Open 'View Employees' to see the current roster and summary metrics. The table shows ID, name, department, role, and salary."
    if "salary" in prompt_lower or "pay" in prompt_lower:
        return "Use the salary field in add or update forms to set or adjust an employee's compensation. Salaries should be numeric values."
    if "help" in prompt_lower or "guide" in prompt_lower:
        return "I can help you with adding, updating, deleting, or viewing employees. Type your question in the assistant field and click Ask Assistant."
    if "current" in prompt_lower and "section" in prompt_lower:
        return f"You are currently on the '{current_section}' section. Use the sidebar menu to switch actions as needed."
    return "Great question! For system guidance, try asking how to add, update, delete, or view employees."

st.set_page_config(page_title="HR System", page_icon="🏢", layout="wide")

st.markdown(
    """
    <style>
    :root {
        color-scheme: light;
    }
    body {
        background: #05123b;
    }
    .stApp {
        background: linear-gradient(180deg, #05123b 0%, #0b2b6f 100%);
        color: #eef6ff;
    }
    .css-18e3th9 {
        padding-top: 0rem;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        padding-left: 2rem;
        padding-right: 2rem;
        background: rgba(6, 21, 62, 0.92);
        border-radius: 24px;
        border: 1px solid rgba(100, 120, 210, 0.18);
        box-shadow: 0 30px 80px rgba(0, 0, 0, 0.18);
    }
    .stButton>button {
        border-radius: 12px;
        padding: 0.9rem 1.6rem;
        font-weight: 700;
        background: linear-gradient(135deg, #4d62d6 0%, #627ef0 100%);
        color: #ffffff;
        border: none;
    }
    .stTextInput>div>div>input,
    .stNumberInput>div>div>input,
    .stTextArea>div>div>textarea,
    .stSelectbox>div>div>div>div,
    .stTextInput>div>div>div>input {
        border-radius: 12px;
        border: 1px solid #2f4d98;
        padding: 0.75rem 1rem;
        background: #081f57;
        color: #eef6ff;
    }
    .stSelectbox>div>div>div>div select,
    .stSelectbox>div>div>div>div input {
        background: #081f57 !important;
        color: #eef6ff !important;
    }
    .stSidebar {
        background: linear-gradient(180deg, #061d56 0%, #0f305f 100%);
        color: #e4e9ff;
    }
    .stSidebar .css-1d391kg,
    .stSidebar .css-1rs6os,
    .stSidebar .css-1n76uvr,
    .stSidebar label {
        color: #e4e9ff;
    }
    .stSidebar h2 {
        color: #ffffff;
    }
    .stMarkdown h1,
    .stMarkdown h2,
    .stMarkdown h3 {
        color: #e4e9ff;
    }
    .stMarkdown p,
    .stMarkdown li,
    .stMarkdown span {
        color: #d5e0ff;
    }
    .metric-card {
        background: #0b1f53;
        border-radius: 24px;
        padding: 1.4rem;
        box-shadow: 0 18px 40px rgba(3, 18, 57, 0.28);
        border: 1px solid rgba(97, 123, 209, 0.9);
        margin-bottom: 1rem;
        color: #eef6ff;
    }
    .metric-card h3,
    .metric-card p {
        color: #eef6ff;
    }
    .hero-card {
        background: linear-gradient(135deg, #1c2b74 0%, #405cd1 100%);
        border-radius: 24px;
        color: #ffffff;
        padding: 2rem;
        box-shadow: 0 25px 60px rgba(14, 33, 95, 0.28);
        margin-bottom: 1.5rem;
    }
    .hero-card h1 {
        margin: 0;
        font-size: 2.1rem;
    }
    .hero-card p {
        margin: 0.5rem 0 0;
        opacity: 0.95;
        line-height: 1.7;
    }
    .dataframe-container {
        border-radius: 24px;
        overflow: hidden;
        box-shadow: 0 18px 40px rgba(3, 18, 57, 0.22);
        background: #07153f;
        border: 1px solid rgba(97, 123, 209, 0.9);
        color: #eef6ff;
    }
    .dataframe-container th,
    .dataframe-container td,
    .dataframe-container span,
    .dataframe-container div {
        color: #eef6ff !important;
    }
    .dataframe-container [class*="row"] {
        color: #eef6ff;
    }
    .assistant-chat {
        padding: 1rem;
        background: rgba(10, 28, 76, 0.95);
        border-radius: 24px;
        border: 1px solid rgba(109, 129, 206, 0.7);
        margin-top: 1rem;
    }
    .assistant-chat .assistant-title {
        margin-bottom: 0.75rem;
        font-size: 0.95rem;
        color: #c5d2ff;
    }
    .assistant-chat .user-bubble,
    .assistant-chat .assistant-bubble {
        display: block;
        padding: 0.95rem 1rem;
        margin-bottom: 0.75rem;
        border-radius: 18px;
        max-width: 100%;
        line-height: 1.6;
        font-size: 0.95rem;
    }
    .assistant-chat .user-bubble {
        background: #1b2a68;
        color: #eef6ff;
        text-align: right;
        border-bottom-right-radius: 4px;
    }
    .assistant-chat .assistant-bubble {
        background: linear-gradient(135deg, #4d62d6 0%, #627ef0 100%);
        color: #ffffff;
        text-align: left;
        border-bottom-left-radius: 4px;
    }
    .assistant-chat .assistant-bubble strong {
        display: block;
        margin-bottom: 0.35rem;
        font-weight: 700;
    }
    .css-1d391kg, .css-1rs6os, .css-1n76uvr {
        color: #eef6ff;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class='hero-card'>
        <h1>🏢 Employee Management System</h1>
        <p>Manage your team with confidence. Add, update, remove, and review employee details from a clean, polished interface.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

menu = ["View Employees", "Add Employee", "Update Employee", "Delete Employee"]
choice = st.sidebar.selectbox("Navigation", menu)

st.sidebar.markdown("### HR Assistant")
assistant_prompt = st.sidebar.text_area("Ask the HR assistant", "How can I add a new employee?", height=120)
assistant_response = ""
if st.sidebar.button("Ask Assistant"):
    assistant_response = get_assistant_response(assistant_prompt, choice)
else:
    if assistant_prompt.strip() == "":
        assistant_response = "Enter a question and click Ask Assistant to get HR guidance."
    else:
        assistant_response = "Type a question and click Ask Assistant for help."

assistant_chat_html = f"""
<div class='assistant-chat'>
    <div class='assistant-title'>HR Assistant Guide</div>
    <div class='user-bubble'>You: {assistant_prompt.strip() or '...'}</div>
    <div class='assistant-bubble'><strong>Assistant:</strong> {assistant_response}</div>
</div>
"""
st.sidebar.markdown(assistant_chat_html, unsafe_allow_html=True)

if choice == "View Employees":
    st.subheader("Employee Roster")

    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            employees = response.json()
            if employees:
                df = pd.DataFrame(employees)
                df = df[['id', 'name', 'department', 'role', 'salary']]
                total_employees = len(df)
                average_salary = df['salary'].mean()
                departments = df['department'].nunique()

                col1, col2, col3 = st.columns(3)
                with col1:
                    st.markdown(
                        """
                        <div class='metric-card'>
                            <h3>Total Employees</h3>
                            <p style='font-size:2rem; font-weight:700; margin:0.5rem 0 0;'>%s</p>
                        </div>
                        """ % total_employees,
                        unsafe_allow_html=True,
                    )
                with col2:
                    st.markdown(
                        """
                        <div class='metric-card'>
                            <h3>Departments</h3>
                            <p style='font-size:2rem; font-weight:700; margin:0.5rem 0 0;'>%s</p>
                        </div>
                        """ % departments,
                        unsafe_allow_html=True,
                    )
                with col3:
                    st.markdown(
                        """
                        <div class='metric-card'>
                            <h3>Avg Salary</h3>
                            <p style='font-size:2rem; font-weight:700; margin:0.5rem 0 0;'>$%0.2f</p>
                        </div>
                        """ % average_salary,
                        unsafe_allow_html=True,
                    )

                csv_buffer = io.StringIO()
                df.to_csv(csv_buffer, index=False)
                csv_bytes = csv_buffer.getvalue().encode('utf-8')

                st.download_button(
                    label="Download Employee Roster as CSV",
                    data=csv_bytes,
                    file_name="employee_roster.csv",
                    mime="text/csv",
                )

                st.markdown("### Employee Roster Dashboard")
                dept_counts = df['department'].value_counts().reset_index()
                dept_counts.columns = ['department', 'count']
                role_salary = df.groupby('role', as_index=False)['salary'].mean()
                dept_salary = df.groupby('department', as_index=False)['salary'].mean()

                chart_col1, chart_col2 = st.columns(2)
                with chart_col1:
                    st.markdown("#### Department Breakdown")
                    pie = alt.Chart(dept_counts).mark_arc(innerRadius=50).encode(
                        theta=alt.Theta(field="count", type="quantitative"),
                        color=alt.Color(field="department", type="nominal", scale=alt.Scale(scheme="blues")),
                        tooltip=[alt.Tooltip(field="department", type="nominal"), alt.Tooltip(field="count", type="quantitative")],
                    ).properties(height=320)
                    st.altair_chart(pie, use_container_width=True)

                with chart_col2:
                    st.markdown("#### Average Salary by Department")
                    bar = alt.Chart(dept_salary).mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6).encode(
                        x=alt.X('department:N', sort='-y', title='Department'),
                        y=alt.Y('salary:Q', title='Average Salary'),
                        color=alt.Color('department:N', scale=alt.Scale(scheme='blues')),
                        tooltip=[alt.Tooltip('department:N'), alt.Tooltip('salary:Q', format='$,.2f')],
                    ).properties(height=320)
                    st.altair_chart(bar, use_container_width=True)

                st.markdown("<div class='dataframe-container'>", unsafe_allow_html=True)
                st.dataframe(df, use_container_width=True, hide_index=True)
                st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.info("No employees found in the system.")
        else:
            st.error("Failed to fetch data. Is the Flask backend running?")
    except requests.exceptions.ConnectionError:
        st.error("Connection Error. Please ensure the Flask API is running on http://127.0.0.1:5000.")

elif choice == "Add Employee":
    st.subheader("Add a New Employee")
    with st.form("add_form", clear_on_submit=True):
        name = st.text_input("Full Name")
        department = st.text_input("Department (e.g., Engineering, HR, Sales)")
        role = st.text_input("Job Role")
        salary = st.number_input("Salary", min_value=0.0, step=1000.0, format="%.2f")
        submitted = st.form_submit_button("Add Employee")

        if submitted:
            if name and department and role and salary:
                data = {"name": name, "department": department, "role": role, "salary": salary}
                res = requests.post(API_URL, json=data)
                if res.status_code == 201:
                    st.success(f"Employee {name} added successfully!")
                    st.balloons()
                else:
                    st.error("Error adding employee. Please check your backend connection.")
            else:
                st.warning("Please fill out all fields.")

elif choice == "Update Employee":
    st.subheader("Update Employee Details")
    emp_id = st.number_input("Employee ID to Update", min_value=1, step=1)

    if st.button("Fetch Details"):
        res = requests.get(f"{API_URL}/{emp_id}")
        if res.status_code == 200:
            emp = res.json()
            st.session_state['update_data'] = emp
            st.success(f"Found employee: {emp['name']}")
        else:
            st.error("Employee ID not found.")

    if 'update_data' in st.session_state:
        emp = st.session_state['update_data']
        with st.form("update_form"):
            st.markdown(f"### Updating data for **{emp['name']}**")
            new_department = st.text_input("Department", value=emp['department'])
            new_role = st.text_input("Job Role", value=emp['role'])
            new_salary = st.number_input("Salary", min_value=0.0, value=float(emp['salary']), step=1000.0)
            updated = st.form_submit_button("Update Employee")

            if updated:
                update_payload = {
                    "department": new_department,
                    "role": new_role,
                    "salary": new_salary,
                }
                update_res = requests.put(f"{API_URL}/{emp_id}", json=update_payload)
                if update_res.status_code == 200:
                    st.success("Employee updated successfully!")
                    del st.session_state['update_data']
                else:
                    st.error("Failed to update employee.")

elif choice == "Delete Employee":
    st.subheader("Remove an Employee")
    emp_id = st.number_input("Employee ID to Delete", min_value=1, step=1)
    if st.button("Delete Employee"):
        res = requests.delete(f"{API_URL}/{emp_id}")
        if res.status_code == 200:
            st.success(f"Employee ID {emp_id} deleted successfully.")
        elif res.status_code == 404:
            st.error("Employee ID not found.")
        else:
            st.error("Failed to delete employee.")

import streamlit as st
import requests
import pandas as pd
from datetime import date

# =========================================================
# CONFIGURATION
# =========================================================

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="EmployeeHub | Management System",
    page_icon="👨‍💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# PROFESSIONAL THEME
# =========================================================

st.markdown(
    """
    <style>
        .stApp {
            background: #f5f7fb;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #111827 0%, #1f2937 100%);
        }

        [data-testid="stSidebar"] * {
            color: #f9fafb;
        }

        .main-header {
            background: linear-gradient(135deg, #111827, #2563eb);
            padding: 28px 32px;
            border-radius: 18px;
            margin-bottom: 24px;
            color: white;
            box-shadow: 0 10px 30px rgba(37, 99, 235, 0.16);
        }

        .main-header h1 {
            margin: 0;
            font-size: 34px;
            font-weight: 800;
        }

        .main-header p {
            margin: 8px 0 0 0;
            opacity: 0.88;
            font-size: 15px;
        }

        .metric-card {
            background: white;
            padding: 20px;
            border-radius: 16px;
            border: 1px solid #e5e7eb;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05);
            min-height: 125px;
        }

        .metric-label {
            color: #6b7280;
            font-size: 14px;
            font-weight: 600;
        }

        .metric-value {
            color: #111827;
            font-size: 30px;
            font-weight: 800;
            margin-top: 8px;
        }

        .section-card {
            background: white;
            padding: 24px;
            border-radius: 16px;
            border: 1px solid #e5e7eb;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.04);
            margin-bottom: 20px;
        }

        .status-online {
            display: inline-block;
            padding: 6px 12px;
            border-radius: 999px;
            background: #dcfce7;
            color: #166534;
            font-size: 12px;
            font-weight: 700;
        }

        .status-offline {
            display: inline-block;
            padding: 6px 12px;
            border-radius: 999px;
            background: #fee2e2;
            color: #991b1b;
            font-size: 12px;
            font-weight: 700;
        }

        div.stButton > button,
        div.stFormSubmitButton > button {
            border-radius: 10px;
            font-weight: 700;
        }

        .small-muted {
            color: #6b7280;
            font-size: 13px;
        }

        footer {
            visibility: hidden;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# API HELPERS
# =========================================================

def api_error(response, fallback="Request failed."):
    try:
        detail = response.json().get("detail")
        if isinstance(detail, list):
            return "; ".join(
                str(item.get("msg", item)) if isinstance(item, dict) else str(item)
                for item in detail
            )
        if detail:
            return str(detail)
    except Exception:
        pass
    return fallback


def request_api(method, endpoint, **kwargs):
    kwargs.setdefault("timeout", 8)
    try:
        response = requests.request(method, f"{API_URL}{endpoint}", **kwargs)
        return response
    except requests.exceptions.ConnectionError:
        st.error(
            f"Cannot connect to FastAPI server at `{API_URL}`. "
            "Start your FastAPI application first."
        )
    except requests.exceptions.Timeout:
        st.error("FastAPI server took too long to respond.")
    except requests.exceptions.RequestException as exc:
        st.error(f"API request failed: {exc}")
    return None


@st.cache_data(ttl=10, show_spinner=False)
def get_departments():
    response = request_api("GET", "/departments")
    if response is not None and response.status_code == 200:
        return response.json()
    return []


@st.cache_data(ttl=10, show_spinner=False)
def get_employees():
    response = request_api("GET", "/Employee/")
    if response is not None and response.status_code == 200:
        return response.json()
    return []


def clear_cache():
    get_departments.clear()
    get_employees.clear()


def refresh_data():
    clear_cache()
    st.rerun()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown("## 👨‍💼 EmployeeHub")
    st.caption("Professional Employee Management")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "📊 Dashboard",
            "🏢 Departments",
            "👨‍💼 Employees",
            "➕ Add Department",
            "➕ Add Employee",
            "✏️ Update Employee",
            "🗑️ Delete Employee",
        ],
    )

    st.divider()

    if st.button("🔄 Refresh Data", width="stretch"):
        refresh_data()

    st.caption("FastAPI + PostgreSQL + Streamlit")
    st.caption(f"API: {API_URL}")

# =========================================================
# LOAD DATA
# =========================================================

departments = get_departments()
employees = get_employees()

employee_df = pd.DataFrame(employees) if employees else pd.DataFrame()
department_df = pd.DataFrame(departments) if departments else pd.DataFrame()

# =========================================================
# HEADER
# =========================================================

st.markdown(
    """
    <div class="main-header">
        <h1>👨‍💼 Employee Management System</h1>
        <p>Manage employees, departments, salaries and organizational data from one professional dashboard.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# API STATUS
# =========================================================

api_check = request_api("GET", "/departments")

if api_check is not None:
    st.markdown(
        '<span class="status-online">● API Connected</span>',
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        '<span class="status-offline">● API Offline</span>',
        unsafe_allow_html=True,
    )

st.write("")

# =========================================================
# DASHBOARD
# =========================================================

if page == "📊 Dashboard":

    st.subheader("📊 Dashboard Overview")
    st.caption("Live summary of your employee management system.")

    total_employees = len(employees)
    total_departments = len(departments)

    total_salary = 0
    average_salary = 0

    if employees:
        salary_values = pd.to_numeric(
            pd.Series([e.get("salary", 0) for e in employees]),
            errors="coerce",
        ).fillna(0)

        total_salary = salary_values.sum()
        average_salary = salary_values.mean()

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Total Employees</div>
                <div class="metric-value">👨‍💼 {total_employees}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Departments</div>
                <div class="metric-value">🏢 {total_departments}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Total Salary</div>
                <div class="metric-value">₹{total_salary:,.0f}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c4:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Average Salary</div>
                <div class="metric-value">₹{average_salary:,.0f}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")

    left, right = st.columns(2)

    with left:
        st.markdown("### 👔 Designation Distribution")

        if employees and "designation" in employee_df.columns:
            designation_counts = (
                employee_df["designation"]
                .fillna("Unknown")
                .value_counts()
                .head(10)
            )
            st.bar_chart(designation_counts)
        else:
            st.info("No employee designation data available.")

    with right:
        st.markdown("### 🏢 Employees by Department")

        if employees and departments:
            dept_map = {
                d.get("id"): d.get("name", "Unknown")
                for d in departments
            }

            chart_df = employee_df.copy()
            if "department_id" in chart_df.columns:
                chart_df["department"] = chart_df["department_id"].map(dept_map)
                chart_df["department"] = chart_df["department"].fillna("Unknown")

                dept_counts = chart_df["department"].value_counts()
                st.bar_chart(dept_counts)
            else:
                st.info("Department information is not available.")
        else:
            st.info("No department data available.")

    st.markdown("### 💰 Salary Overview")

    if employees and "salary" in employee_df.columns:
        salary_chart = pd.to_numeric(
            employee_df["salary"], errors="coerce"
        ).fillna(0)

        chart_data = pd.DataFrame(
            {
                "Employee": employee_df.get(
                    "name",
                    pd.Series(range(1, len(employee_df) + 1)),
                ),
                "Salary": salary_chart,
            }
        ).set_index("Employee")

        st.bar_chart(chart_data)
    else:
        st.info("No salary data available.")

# =========================================================
# DEPARTMENTS
# =========================================================

elif page == "🏢 Departments":

    st.subheader("🏢 Department Management")

    if not departments:
        st.info("No departments found.")
    else:
        df = department_df.copy()

        search = st.text_input(
            "🔎 Search Department",
            placeholder="Search by department or manager...",
        )

        if search:
            mask = df.astype(str).apply(
                lambda col: col.str.contains(search, case=False, na=False)
            ).any(axis=1)
            df = df[mask]

        st.write(f"Showing **{len(df)}** department(s).")

        st.dataframe(
            df,
            width="stretch",
            hide_index=True,
        )

        st.download_button(
            "⬇️ Download Departments CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="departments.csv",
            mime="text/csv",
            width="stretch",
        )

# =========================================================
# EMPLOYEES
# =========================================================

elif page == "👨‍💼 Employees":

    st.subheader("👨‍💼 Employee Directory")

    if not employees:
        st.info("No employees found.")
    else:
        df = employee_df.copy()

        col1, col2, col3 = st.columns([2, 1, 1])

        with col1:
            search = st.text_input(
                "🔎 Search",
                placeholder="Name, email or designation...",
            )

        with col2:
            designation_options = ["All"]
            if "designation" in df.columns:
                designation_options += sorted(
                    df["designation"].dropna().astype(str).unique().tolist()
                )

            selected_designation = st.selectbox(
                "Designation",
                designation_options,
            )

        with col3:
            min_salary = 0
            max_salary = 3000000

            if "salary" in df.columns:
                numeric_salary = pd.to_numeric(
                    df["salary"], errors="coerce"
                ).fillna(0)

                if len(numeric_salary):
                    min_salary = int(numeric_salary.min())
                    max_salary = int(numeric_salary.max())

            salary_filter = st.slider(
                "Minimum Salary",
                min_value=0,
                max_value=max(3000000, max_salary),
                value=min_salary,
                step=1000,
            )

        if search:
            mask = df.astype(str).apply(
                lambda col: col.str.contains(search, case=False, na=False)
            ).any(axis=1)
            df = df[mask]

        if selected_designation != "All" and "designation" in df.columns:
            df = df[df["designation"].astype(str) == selected_designation]

        if "salary" in df.columns:
            df["_salary_numeric"] = pd.to_numeric(
                df["salary"], errors="coerce"
            ).fillna(0)
            df = df[df["_salary_numeric"] >= salary_filter]
            df = df.drop(columns=["_salary_numeric"])

        st.write(f"Showing **{len(df)}** employee(s).")

        st.dataframe(
            df,
            width="stretch",
            hide_index=True,
        )

        st.download_button(
            "⬇️ Download Employee CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="employees.csv",
            mime="text/csv",
            width="stretch",
        )

# =========================================================
# ADD DEPARTMENT
# =========================================================

elif page == "➕ Add Department":

    st.subheader("➕ Create New Department")

    with st.container(border=True):
        with st.form("department_add_form", clear_on_submit=True):

            col1, col2 = st.columns(2)

            with col1:
                department_name = st.text_input(
                    "Department Name *",
                    placeholder="e.g. Human Resources",
                )

            with col2:
                manager_name = st.text_input(
                    "Manager Name *",
                    placeholder="e.g. Rahul Sharma",
                )

            submitted = st.form_submit_button(
                "➕ Add Department",
                type="primary",
                width="stretch",
            )

            if submitted:
                if not department_name.strip():
                    st.warning("Please enter department name.")
                elif not manager_name.strip():
                    st.warning("Please enter manager name.")
                else:
                    payload = {
                        "name": department_name.strip(),
                        "manager_name": manager_name.strip(),
                    }

                    response = request_api(
                        "POST",
                        "/departments",
                        json=payload,
                    )

                    if response is not None:
                        if response.status_code in (200, 201):
                            st.success("✅ Department added successfully.")
                            clear_cache()
                            st.rerun()
                        else:
                            st.error(
                                api_error(
                                    response,
                                    "Unable to add department.",
                                )
                            )

# =========================================================
# ADD EMPLOYEE
# =========================================================

elif page == "➕ Add Employee":

    st.subheader("➕ Create New Employee")

    if not departments:
        st.warning(
            "No departments found. Create a department before adding an employee."
        )
    else:
        department_options = {
            d["name"]: d["id"] for d in departments
        }

        with st.container(border=True):
            with st.form("employee_add_form", clear_on_submit=True):

                col1, col2 = st.columns(2)

                with col1:
                    name = st.text_input(
                        "Employee Name *",
                        placeholder="Enter full name",
                    )

                    email = st.text_input(
                        "Email *",
                        placeholder="employee@example.com",
                    )

                    designation = st.text_input(
                        "Designation *",
                        placeholder="e.g. Data Analyst",
                    )

                with col2:
                    salary = st.number_input(
                        "Salary *",
                        min_value=1000,
                        max_value=3000000,
                        value=25000,
                        step=1000,
                    )

                    joining_date = st.date_input(
                        "Joining Date *",
                        value=date.today(),
                    )

                    selected_department = st.selectbox(
                        "Department *",
                        list(department_options.keys()),
                    )

                submitted = st.form_submit_button(
                    "➕ Add Employee",
                    type="primary",
                    width="stretch",
                )

                if submitted:
                    if not name.strip():
                        st.warning("Please enter employee name.")
                    elif not email.strip():
                        st.warning("Please enter employee email.")
                    elif "@" not in email or "." not in email:
                        st.warning("Please enter a valid email address.")
                    elif not designation.strip():
                        st.warning("Please enter designation.")
                    else:
                        payload = {
                            "name": name.strip(),
                            "salary": int(salary),
                            "designation": designation.strip(),
                            "joining_date": str(joining_date),
                            "email": email.strip(),
                            "department_id": department_options[
                                selected_department
                            ],
                        }

                        response = request_api(
                            "POST",
                            "/Employee/",
                            json=payload,
                        )

                        if response is not None:
                            if response.status_code in (200, 201):
                                st.success("✅ Employee added successfully.")
                                clear_cache()
                                st.rerun()
                            else:
                                st.error(
                                    api_error(
                                        response,
                                        "Unable to add employee.",
                                    )
                                )

# =========================================================
# UPDATE EMPLOYEE
# =========================================================

elif page == "✏️ Update Employee":

    st.subheader("✏️ Update Employee")

    if not employees:
        st.info("No employees available.")
    else:
        employee_ids = [
            int(e["id"]) for e in employees if e.get("id") is not None
        ]

        selected_id = st.selectbox(
            "Select Employee",
            employee_ids,
            format_func=lambda x: (
                next(
                    (
                        f"{e.get('name', 'Unknown')} — ID {x}"
                        for e in employees
                        if int(e.get("id", -1)) == x
                    ),
                    f"Employee ID {x}",
                )
            ),
        )

        if st.button("🔍 Fetch Employee", type="primary"):
            response = request_api(
                "GET",
                f"/Employee/{selected_id}",
            )

            if response is not None and response.status_code == 200:
                st.session_state["employee_data"] = response.json()
                st.session_state["update_employee_id"] = selected_id
                st.success("Employee loaded.")
            elif response is not None:
                st.error(api_error(response, "Employee not found."))

        if "employee_data" in st.session_state:
            data = st.session_state["employee_data"]
            departments = get_departments()

            if not departments:
                st.error("Unable to load departments.")
            else:
                department_options = {
                    d["name"]: d["id"] for d in departments
                }

                current_department_id = data.get("department_id")

                current_department_name = next(
                    (
                        name
                        for name, dept_id in department_options.items()
                        if dept_id == current_department_id
                    ),
                    list(department_options.keys())[0],
                )

                with st.container(border=True):
                    with st.form("employee_update_form"):

                        col1, col2 = st.columns(2)

                        with col1:
                            name = st.text_input(
                                "Employee Name *",
                                value=str(data.get("name", "")),
                            )

                            email = st.text_input(
                                "Email *",
                                value=str(data.get("email", "")),
                            )

                            designation = st.text_input(
                                "Designation *",
                                value=str(data.get("designation", "")),
                            )

                        with col2:
                            salary = st.number_input(
                                "Salary *",
                                min_value=1000,
                                max_value=3000000,
                                value=int(data.get("salary", 1000)),
                                step=1000,
                            )

                            try:
                                current_date = pd.to_datetime(
                                    data.get("joining_date")
                                ).date()
                            except Exception:
                                current_date = date.today()

                            joining_date = st.date_input(
                                "Joining Date *",
                                value=current_date,
                            )

                            selected_department = st.selectbox(
                                "Department *",
                                list(department_options.keys()),
                                index=list(
                                    department_options.keys()
                                ).index(current_department_name),
                            )

                        submitted = st.form_submit_button(
                            "💾 Save Changes",
                            type="primary",
                            width="stretch",
                        )

                        if submitted:
                            if not name.strip():
                                st.warning("Please enter employee name.")
                            elif not email.strip():
                                st.warning("Please enter employee email.")
                            elif not designation.strip():
                                st.warning("Please enter designation.")
                            else:
                                payload = {
                                    "name": name.strip(),
                                    "salary": int(salary),
                                    "designation": designation.strip(),
                                    "joining_date": str(joining_date),
                                    "email": email.strip(),
                                    "department_id": department_options[
                                        selected_department
                                    ],
                                }

                                response = request_api(
                                    "PUT",
                                    f"/Employee/{selected_id}",
                                    json=payload,
                                )

                                if response is not None:
                                    if response.status_code == 200:
                                        st.success(
                                            "✅ Employee updated successfully."
                                        )
                                        st.session_state.pop(
                                            "employee_data", None
                                        )
                                        clear_cache()
                                        st.rerun()
                                    else:
                                        st.error(
                                            api_error(
                                                response,
                                                "Failed to update employee.",
                                            )
                                        )

# =========================================================
# DELETE EMPLOYEE
# =========================================================

elif page == "🗑️ Delete Employee":

    st.subheader("🗑️ Delete Employee")

    if not employees:
        st.info("No employees available.")
    else:
        employee_lookup = {
            int(e["id"]): e for e in employees if e.get("id") is not None
        }

        delete_id = st.selectbox(
            "Select Employee",
            list(employee_lookup.keys()),
            format_func=lambda x: (
                f"{employee_lookup[x].get('name', 'Unknown')} "
                f"— ID {x}"
            ),
        )

        selected_employee = employee_lookup[delete_id]

        st.warning(
            f"You are about to delete **{selected_employee.get('name', 'this employee')}**. "
            "This action cannot be undone from this interface."
        )

        confirm = st.checkbox(
            "I understand that this employee will be permanently deleted."
        )

        if st.button(
            "🗑️ Delete Employee",
            type="primary",
            disabled=not confirm,
        ):
            response = request_api(
                "DELETE",
                f"/Employee/{delete_id}",
            )

            if response is not None:
                if response.status_code in (200, 204):
                    message = "Employee deleted successfully."

                    try:
                        message = response.json().get(
                            "message", message
                        )
                    except Exception:
                        pass

                    st.success(f"✅ {message}")
                    clear_cache()
                    st.rerun()
                elif response.status_code == 404:
                    st.error("Employee not found.")
                else:
                    st.error(
                        api_error(
                            response,
                            "Unable to delete employee.",
                        )
                    )

# =========================================================
# FOOTER
# =========================================================

st.divider()
st.caption(
    "EmployeeHub • Streamlit frontend • FastAPI backend • PostgreSQL database"
)

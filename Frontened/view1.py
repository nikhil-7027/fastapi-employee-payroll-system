# =========================================================
# IMPORT REQUIRED LIBRARIES
# =========================================================

import streamlit as st
import requests
import pandas as pd


# =========================================================
# FASTAPI SERVER URL
# =========================================================

API_URL = "http://127.0.0.1:8000"


# =========================================================
# CONFIGURE STREAMLIT PAGE
# =========================================================

st.set_page_config(
    page_title="Employee Management System",
    page_icon="👨‍💼",
    layout="wide"
)


# =========================================================
# APPLICATION TITLE
# =========================================================

st.title("👨‍💼 Employee Management System")

st.write(
    "Manage Departments and Employees using FastAPI + PostgreSQL"
)


# =========================================================
# CREATE TABS
# =========================================================

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    [
        "🏢 View Departments",
        "➕ Add Department",
        "👨‍💼 View Employees",
        "➕ Add Employee",
        "✏️ Update Employee",
        "🗑️ Delete Employee"
    ]
)


# =========================================================
# TAB 1 : VIEW ALL DEPARTMENTS
# =========================================================

with tab1:

    st.subheader("🏢 All Departments")

    try:

        response = requests.get(
            f"{API_URL}/departments",
            timeout=5
        )

        if response.status_code == 200:

            departments = response.json()

            if departments:

                df = pd.DataFrame(departments)

                st.dataframe(
                    df,
                    use_container_width=True
                )

            else:

                st.info("No departments found.")

        else:

            st.error(
                "Unable to fetch departments from server."
            )

    except requests.exceptions.RequestException:

        st.error(
            "Cannot connect to FastAPI server."
        )


# =========================================================
# TAB 2 : ADD DEPARTMENT
# =========================================================

with tab2:

    st.subheader("➕ Add New Department")

    with st.form("department_add_form"):

        department_name = st.text_input(
            "Department Name"
        )

        manager_name = st.text_input(
            "Manager Name"
        )

        submitted = st.form_submit_button(
            "Add Department"
        )

        if submitted:

            # Validation

            if not department_name.strip():

                st.warning(
                    "Please enter department name."
                )

            elif not manager_name.strip():

                st.warning(
                    "Please enter manager name."
                )

            else:

                payload = {

                    "name": department_name,

                    "manager_name": manager_name

                }

                try:

                    response = requests.post(

                        f"{API_URL}/departments",

                        json=payload,

                        timeout=5
                    )

                    if response.status_code == 201:

                        st.success(
                            "Department added successfully."
                        )

                        st.json(
                            response.json()
                        )

                    else:

                        try:

                            error_message = (
                                response.json()
                                .get(
                                    "detail",
                                    "Unable to add department."
                                )
                            )

                        except Exception:

                            error_message = (
                                "Unable to add department."
                            )

                        st.error(error_message)

                except requests.exceptions.RequestException:

                    st.error(
                        "Cannot connect to FastAPI server."
                    )


# =========================================================
# TAB 3 : VIEW ALL EMPLOYEES
# =========================================================

with tab3:

    st.subheader("👨‍💼 All Employees")

    try:

        response = requests.get(
            f"{API_URL}/Employee/",
            timeout=5
        )

        if response.status_code == 200:

            employees = response.json()

            if employees:

                df = pd.DataFrame(employees)

                st.dataframe(
                    df,
                    use_container_width=True
                )

            else:

                st.info("No employees found.")

        else:

            st.error(
                "Unable to fetch employees from server."
            )

    except requests.exceptions.RequestException:

        st.error(
            "Cannot connect to FastAPI server."
        )


# =========================================================
# FUNCTION : GET DEPARTMENTS
# =========================================================

def get_departments():

    try:

        response = requests.get(
            f"{API_URL}/departments",
            timeout=5
        )

        if response.status_code == 200:

            return response.json()

        else:

            return []

    except requests.exceptions.RequestException:

        return []


# =========================================================
# TAB 4 : ADD EMPLOYEE
# =========================================================

with tab4:

    st.subheader("➕ Add New Employee")

    # Get departments from FastAPI

    departments = get_departments()

    if not departments:

        st.warning(
            "No departments found. "
            "Please create a department first."
        )

    else:

        # Create dictionary
        # Department name → Department ID

        department_options = {
            department["name"]: department["id"]
            for department in departments
        }

        with st.form("employee_add_form"):

            # Employee Name

            name = st.text_input(
                "Employee Name"
            )

            # Email

            email = st.text_input(
                "Email"
            )

            # Salary

            salary = st.number_input(
                "Salary",
                min_value=1000,
                max_value=3000000,
                step=1000
            )

            # Designation

            designation = st.text_input(
                "Designation"
            )

            # Joining Date

            joining_date = st.date_input(
                "Joining Date"
            )

            # Department Dropdown

            selected_department = st.selectbox(
                "Department",
                list(department_options.keys())
            )

            # Submit

            submitted = st.form_submit_button(
                "Add Employee"
            )

            if submitted:

                if not name.strip():

                    st.warning(
                        "Please enter employee name."
                    )

                elif not email.strip():

                    st.warning(
                        "Please enter employee email."
                    )

                elif not designation.strip():

                    st.warning(
                        "Please enter designation."
                    )

                else:

                    # Get Department ID

                    department_id = department_options[
                        selected_department
                    ]

                    payload = {

                        "name": name,

                        "salary": int(salary),

                        "designation": designation,

                        "joining_date": str(joining_date),

                        "email": email,

                        "department_id": department_id

                    }

                    try:

                        response = requests.post(

                            f"{API_URL}/Employee/",

                            json=payload,

                            timeout=5
                        )

                        if response.status_code == 201:

                            st.success(
                                "Employee added successfully."
                            )

                            st.json(
                                response.json()
                            )

                        else:

                            try:

                                error_message = (
                                    response.json()
                                    .get(
                                        "detail",
                                        "Unable to add employee."
                                    )
                                )

                            except Exception:

                                error_message = (
                                    "Unable to add employee."
                                )

                            st.error(error_message)

                    except requests.exceptions.RequestException:

                        st.error(
                            "Cannot connect to FastAPI server."
                        )


# =========================================================
# TAB 5 : UPDATE EMPLOYEE
# =========================================================

with tab5:

    st.subheader("✏️ Update Employee")

    update_id = st.number_input(

        "Employee ID",

        min_value=1,

        step=1,

        key="update_employee_id"

    )


    # -----------------------------------------------------
    # FETCH EMPLOYEE
    # -----------------------------------------------------

    if st.button(
        "Fetch Employee",
        key="fetch_employee_button"
    ):

        try:

            response = requests.get(

                f"{API_URL}/Employee/{update_id}",

                timeout=5
            )

            if response.status_code == 200:

                st.session_state[
                    "employee_data"
                ] = response.json()

            else:

                st.error(
                    "Employee not found."
                )

                st.session_state.pop(
                    "employee_data",
                    None
                )

        except requests.exceptions.RequestException:

            st.error(
                "Cannot connect to FastAPI server."
            )


    # -----------------------------------------------------
    # UPDATE FORM
    # -----------------------------------------------------

    if "employee_data" in st.session_state:

        data = st.session_state[
            "employee_data"
        ]

        departments = get_departments()

        if not departments:

            st.error(
                "Unable to load departments."
            )

        else:

            department_options = {

                department["name"]: department["id"]

                for department in departments

            }


            # Find current department

            current_department_id = data[
                "department_id"
            ]


            current_department_name = next(

                (
                    name
                    for name, department_id
                    in department_options.items()
                    if department_id
                    == current_department_id
                ),

                list(
                    department_options.keys()
                )[0]

            )


            with st.form("employee_update_form"):

                name = st.text_input(

                    "Employee Name",

                    value=data["name"]

                )


                email = st.text_input(

                    "Email",

                    value=data["email"]

                )


                salary = st.number_input(

                    "Salary",

                    min_value=1000,

                    max_value=3000000,

                    value=int(data["salary"]),

                    step=1000

                )


                designation = st.text_input(

                    "Designation",

                    value=data["designation"]

                )


                joining_date = st.date_input(

                    "Joining Date",

                    value=pd.to_datetime(
                        data["joining_date"]
                    ).date()

                )


                selected_department = st.selectbox(

                    "Department",

                    list(
                        department_options.keys()
                    ),

                    index=list(
                        department_options.keys()
                    ).index(
                        current_department_name
                    )

                )


                submitted = st.form_submit_button(

                    "Update Employee"

                )


                if submitted:

                    department_id = (
                        department_options[
                            selected_department
                        ]
                    )


                    payload = {

                        "name": name,

                        "salary": int(salary),

                        "designation": designation,

                        "joining_date": str(
                            joining_date
                        ),

                        "email": email,

                        "department_id":
                            department_id

                    }


                    try:

                        response = requests.put(

                            f"{API_URL}/Employee/{update_id}",

                            json=payload,

                            timeout=5

                        )


                        if response.status_code == 200:

                            st.success(

                                "Employee updated successfully."

                            )

                            st.json(
                                response.json()
                            )

                            st.session_state.pop(
                                "employee_data",
                                None
                            )

                        else:

                            try:

                                error_message = (
                                    response.json()
                                    .get(
                                        "detail",
                                        "Failed to update employee."
                                    )
                                )

                            except Exception:

                                error_message = (
                                    "Failed to update employee."
                                )

                            st.error(
                                error_message
                            )


                    except requests.exceptions.RequestException:

                        st.error(
                            "Cannot connect to FastAPI server."
                        )


# =========================================================
# TAB 6 : DELETE EMPLOYEE
# =========================================================

with tab6:

    st.subheader("🗑️ Delete Employee")

    delete_id = st.number_input(

        "Employee ID",

        min_value=1,

        step=1,

        key="delete_employee_id"

    )


    if st.button(

        "Delete Employee",

        type="primary"

    ):

        try:

            response = requests.delete(

                f"{API_URL}/Employee/{delete_id}",

                timeout=5

            )


            if response.status_code == 200:

                st.success(

                    response.json()["message"]

                )


            elif response.status_code == 404:

                st.error(
                    "Employee not found."
                )


            else:

                st.error(
                    "Unable to delete employee."
                )


        except requests.exceptions.RequestException:

            st.error(
                "Cannot connect to FastAPI server."
            )
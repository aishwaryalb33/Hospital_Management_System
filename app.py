# ==========================================================
# HOSPITAL MANAGEMENT SYSTEM
# FRONTEND USING STREAMLIT
# ==========================================================

# Import required libraries
import streamlit as st
import requests


# ==========================================================
# API URL
# ==========================================================

API_URL = "https://hospital-management-system-okkp.onrender.com"


# ==========================================================
# DROPDOWN OPTIONS
# ==========================================================

GENDERS = ["Male", "Female", "Other"]

BLOOD_GROUPS = [
    "A+", "A-", "B+", "B-",
    "O+", "O-", "AB+", "AB-"
]

ROOM_TYPES = [
    "General",
    "Semi-Private",
    "Private",
    "ICU"
]

ADMISSION_STATUSES = [
    "Admitted",
    "Discharged",
    "Under Observation"
]


# ==========================================================
# STREAMLIT PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Hospital Management System",
    page_icon="🏥",
    layout="wide"
)


# ==========================================================
# COMMON FUNCTIONS
# ==========================================================

# Function to handle API errors
def handle_error(error):

    if isinstance(error, requests.exceptions.ConnectionError):
        st.error(
            "Backend is not running. Please start FastAPI first."
        )

    elif isinstance(error, requests.exceptions.Timeout):
        st.error("Request timed out. Please try again.")

    else:
        st.error(f"Something went wrong: {error}")


# Function to display patient records
def display_patients(data):

    if isinstance(data, list):

        if len(data) > 0:

            st.success(
                f"Total Patients Found: {len(data)}"
            )

            st.dataframe(
                data,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning("No patients found.")

    elif isinstance(data, dict):

        if "message" in data:

            st.info(data["message"])

        else:

            st.json(data)


# Function to display patient registration/update form
def patient_form(prefix):

    col1, col2 = st.columns(2)

    with col1:

        patient_id = st.number_input(
            "Patient ID",
            min_value=1,
            step=1,
            key=prefix + "_id"
        )

        patient_name = st.text_input(
            "Patient Name",
            key=prefix + "_name"
        )

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120,
            step=1,
            key=prefix + "_age"
        )

        gender = st.selectbox(
            "Gender",
            GENDERS,
            key=prefix + "_gender"
        )

        blood_group = st.selectbox(
            "Blood Group",
            BLOOD_GROUPS,
            key=prefix + "_blood"
        )

    with col2:

        disease = st.text_input(
            "Disease",
            key=prefix + "_disease"
        )

        doctor = st.text_input(
            "Doctor Assigned",
            key=prefix + "_doctor"
        )

        room_type = st.selectbox(
            "Room Type",
            ROOM_TYPES,
            key=prefix + "_room"
        )

        admission_status = st.selectbox(
            "Admission Status",
            ADMISSION_STATUSES,
            key=prefix + "_status"
        )

    patient = {

        "id": int(patient_id),

        "patient_name": patient_name.strip(),

        "age": int(age),

        "gender": gender,

        "blood_group": blood_group,

        "disease": disease.strip(),

        "doctor": doctor.strip(),

        "room_type": room_type,

        "admission_status": admission_status

    }

    return patient


# Function to validate patient text fields
def validate_patient(patient):

    if not patient["patient_name"]:
        st.error("Please enter patient name.")
        return False

    if not patient["disease"]:
        st.error("Please enter disease name.")
        return False

    if not patient["doctor"]:
        st.error("Please enter doctor name.")
        return False

    return True


# ==========================================================
# SIDEBAR NAVIGATION
# ==========================================================

st.sidebar.title("🏥 Hospital Management")

st.sidebar.write("Patient Management System")

page = st.sidebar.selectbox(

    "Select Page",

    [
        "Home",
        "View All Patients",
        "Search Patient",
        "Filter Patients",
        "Register New Patient",
        "Update Patient",
        "Delete Patient"
    ]

)

st.sidebar.markdown("---")

st.sidebar.info(
    "Hospital Management System\n\n"
    "Frontend: Streamlit\n"
    "Backend: FastAPI"
)


# ==========================================================
# PAGE 1: HOME PAGE
# ==========================================================

if page == "Home":

    st.title("🏥 Hospital Management System")

    st.subheader("Welcome to Hospital Management System")

    st.markdown("---")

    st.write(
        "Welcome, Receptionist!"
    )

    st.write(
        """
        This application is designed to manage hospital
        patient records in an easy and efficient way.

        Using this application, you can:

        - Register new patients.
        - View all patient records.
        - Search patients using Patient ID.
        - Filter patients using different criteria.
        - Update patient information.
        - Delete patient records.
        """
    )

    st.markdown("---")

    st.subheader("Technologies Used")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Frontend", "Streamlit")
    col2.metric("Backend", "FastAPI")
    col3.metric("Server", "Uvicorn")
    col4.metric("Communication", "Requests")


# ==========================================================
# PAGE 2: VIEW ALL PATIENTS
# ==========================================================

elif page == "View All Patients":

    st.title("📋 View All Patients")

    st.write(
        "Click the button below to view all patient records."
    )

    if st.button("Load All Patients"):

        try:

            response = requests.get(
                f"{API_URL}/patients",
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            display_patients(data)

        except requests.exceptions.RequestException as error:

            handle_error(error)


# ==========================================================
# PAGE 3: SEARCH PATIENT BY ID
# ==========================================================

elif page == "Search Patient":

    st.title("🔍 Search Patient")

    st.write("Enter Patient ID to search patient details.")

    patient_id = st.number_input(
        "Enter Patient ID",
        min_value=1,
        step=1
    )

    if st.button("Search Patient"):

        try:

            response = requests.get(
                f"{API_URL}/patients/{int(patient_id)}",
                timeout=10
            )

            if response.status_code == 404:

                st.error("Patient ID not found.")

            else:

                response.raise_for_status()

                st.success("Patient found successfully!")

                st.json(response.json())

        except requests.exceptions.RequestException as error:

            handle_error(error)


# ==========================================================
# PAGE 4: FILTER PATIENTS
# ==========================================================

elif page == "Filter Patients":

    st.title("🔎 Filter Patients")

    st.write(
        "Select the required criteria to filter patient records."
    )

    col1, col2 = st.columns(2)

    with col1:

        gender = st.selectbox(
            "Select Gender",
            ["All"] + GENDERS
        )

        blood_group = st.selectbox(
            "Select Blood Group",
            ["All"] + BLOOD_GROUPS
        )

    with col2:

        disease = st.text_input(
            "Enter Disease Name"
        )

        admission_status = st.selectbox(
            "Select Admission Status",
            ["All"] + ADMISSION_STATUSES
        )

    if st.button("Apply Filters"):

        # Create query parameters dictionary
        params = {}

        if gender != "All":

            params["gender"] = gender

        if blood_group != "All":

            params["blood_group"] = blood_group

        if disease.strip():

            params["disease"] = disease.strip()

        if admission_status != "All":

            params["admission_status"] = admission_status

        try:

            response = requests.get(
                f"{API_URL}/patients/filter",
                params=params,
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            display_patients(data)

        except requests.exceptions.RequestException as error:

            handle_error(error)


# ==========================================================
# PAGE 5: REGISTER NEW PATIENT
# ==========================================================

elif page == "Register New Patient":

    st.title("➕ Register New Patient")

    st.write(
        "Enter the following details to register a new patient."
    )

    with st.form("register_form"):

        patient = patient_form("register")

        submit = st.form_submit_button(
            "Register Patient"
        )

    if submit:

        if validate_patient(patient):

            try:

                response = requests.post(
                    f"{API_URL}/patients",
                    json=patient,
                    timeout=10
                )

                if response.status_code == 400:

                    st.error(
                        response.json().get(
                            "detail",
                            "Registration failed"
                        )
                    )

                else:

                    response.raise_for_status()

                    st.success(
                        "Patient registered successfully!"
                    )

                    st.json(response.json())

            except requests.exceptions.RequestException as error:

                handle_error(error)


# ==========================================================
# PAGE 6: UPDATE PATIENT
# ==========================================================

elif page == "Update Patient":

    st.title("✏️ Update Patient Details")

    st.write(
        "Enter the patient ID and updated patient information."
    )

    with st.form("update_form"):

        patient = patient_form("update")

        submit = st.form_submit_button(
            "Update Patient"
        )

    if submit:

        if validate_patient(patient):

            try:

                response = requests.put(
                    f"{API_URL}/patients/{patient['id']}",
                    json=patient,
                    timeout=10
                )

                if response.status_code == 404:

                    st.error("Patient ID not found.")

                else:

                    response.raise_for_status()

                    st.success(
                        "Patient details updated successfully!"
                    )

                    st.json(response.json())

            except requests.exceptions.RequestException as error:

                handle_error(error)


# ==========================================================
# PAGE 7: DELETE PATIENT
# ==========================================================

elif page == "Delete Patient":

    st.title("🗑️ Delete Patient")

    st.write(
        "Enter the Patient ID to delete the patient record."
    )

    patient_id = st.number_input(
        "Enter Patient ID",
        min_value=1,
        step=1
    )

    st.warning(
        "Please confirm before deleting the patient record."
    )

    confirm = st.checkbox(
        "I confirm that I want to delete this patient."
    )

    if st.button("Delete Patient"):

        if confirm:

            try:

                response = requests.delete(
                    f"{API_URL}/patients/{int(patient_id)}",
                    timeout=10
                )

                if response.status_code == 404:

                    st.error("Patient ID not found.")

                else:

                    response.raise_for_status()

                    st.success(
                        "Patient deleted successfully!"
                    )

                    st.json(response.json())

            except requests.exceptions.RequestException as error:

                handle_error(error)

        else:

            st.warning(
                "Please select the confirmation checkbox first."
            )


# ==========================================================
# END OF FRONTEND APPLICATION
# ==========================================================

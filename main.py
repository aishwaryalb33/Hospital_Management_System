# =====================================================
# HOSPITAL MANAGEMENT SYSTEM
# BACKEND USING FASTAPI
# =====================================================

# Import required libraries
from fastapi import FastAPI, Query, Body, HTTPException


# =====================================================
# TASK 1: CREATE FASTAPI APPLICATION
# =====================================================

app = FastAPI(
    title="Hospital Management System",
    description="Backend API for managing hospital patient records",
    version="1.0"
)


# =====================================================
# TASK 2: CREATE PATIENT DATA LIST
# =====================================================

# Initially storing 5 sample patient records
# Data is stored in a Python list of dictionaries

patients = [

    {
        "id": 1,
        "patient_name": "Ravi Kumar",
        "age": 34,
        "gender": "Male",
        "blood_group": "O+",
        "disease": "Fever",
        "doctor": "Dr. Sharma",
        "room_type": "General",
        "admission_status": "Admitted"
    },

    {
        "id": 2,
        "patient_name": "Priya Singh",
        "age": 28,
        "gender": "Female",
        "blood_group": "A+",
        "disease": "Diabetes",
        "doctor": "Dr. Mehta",
        "room_type": "Private",
        "admission_status": "Under Observation"
    },

    {
        "id": 3,
        "patient_name": "Arjun Reddy",
        "age": 45,
        "gender": "Male",
        "blood_group": "B+",
        "disease": "BP",
        "doctor": "Dr. Rao",
        "room_type": "Semi-Private",
        "admission_status": "Admitted"
    },

    {
        "id": 4,
        "patient_name": "Lakshmi Devi",
        "age": 60,
        "gender": "Female",
        "blood_group": "AB+",
        "disease": "Arthritis",
        "doctor": "Dr. Sharma",
        "room_type": "ICU",
        "admission_status": "Admitted"
    },

    {
        "id": 5,
        "patient_name": "Mohammed Aslam",
        "age": 38,
        "gender": "Male",
        "blood_group": "O-",
        "disease": "Typhoid",
        "doctor": "Dr. Khan",
        "room_type": "General",
        "admission_status": "Discharged"
    }

]


# =====================================================
# TASK 3: CREATE HOME ROUTE
# METHOD: GET
# URL: /
# =====================================================

@app.get("/")
def home():

    return {
        "message": "Hospital Management API is running!"
    }


# =====================================================
# TASK 4: GET ALL PATIENTS
# METHOD: GET
# URL: /patients
# =====================================================

@app.get("/patients")
def get_all_patients():

    # Check whether patient list is empty
    if len(patients) == 0:

        return {
            "message": "No patients found"
        }

    # Return all patient records
    return patients


# =====================================================
# TASK 5: GET PATIENT BY ID
# METHOD: GET
# URL: /patients/{patient_id}
# PATH PARAMETER
# =====================================================

@app.get("/patients/{patient_id}")
def get_patient_by_id(patient_id: int):

    # Search patient using patient ID
    for patient in patients:

        if patient["id"] == patient_id:

            return patient

    # Return error if patient is not found
    raise HTTPException(
        status_code=404,
        detail=f"Patient with ID {patient_id} not found"
    )


# =====================================================
# TASK 6: FILTER PATIENTS
# METHOD: GET
# URL: /patients/filter
# QUERY PARAMETERS
# =====================================================

@app.get("/patients/filter")
def filter_patients(

    gender: str = Query(default=None),

    blood_group: str = Query(default=None),

    disease: str = Query(default=None),

    admission_status: str = Query(default=None)

):

    # Create an empty list for filtered patients
    filtered_patients = []

    # Check each patient
    for patient in patients:

        # Gender condition
        gender_match = (
            gender is None or
            patient["gender"].lower() == gender.lower()
        )

        # Blood group condition
        blood_group_match = (
            blood_group is None or
            patient["blood_group"].lower() == blood_group.lower()
        )

        # Disease condition
        disease_match = (
            disease is None or
            disease.lower() in patient["disease"].lower()
        )

        # Admission status condition
        status_match = (
            admission_status is None or
            patient["admission_status"].lower() == admission_status.lower()
        )

        # Check all conditions together
        if (
            gender_match
            and blood_group_match
            and disease_match
            and status_match
        ):

            filtered_patients.append(patient)

    # Return matching patient records
    return filtered_patients


# =====================================================
# TASK 7: REGISTER NEW PATIENT
# METHOD: POST
# URL: /patients
# REQUEST BODY
# =====================================================

@app.post("/patients", status_code=201)
def add_patient(patient: dict = Body(...)):

    # List of required fields
    required_fields = [
        "id",
        "patient_name",
        "age",
        "gender",
        "blood_group",
        "disease",
        "doctor",
        "room_type",
        "admission_status"
    ]

    # Check whether all required fields are present
    for field in required_fields:

        if field not in patient:

            raise HTTPException(
                status_code=400,
                detail=f"Missing required field: {field}"
            )

    # Check whether patient ID already exists
    for existing_patient in patients:

        if existing_patient["id"] == patient["id"]:

            raise HTTPException(
                status_code=400,
                detail="Patient ID already exists"
            )

    # Add new patient to the list
    patients.append(patient)

    return {
        "message": "Patient registered successfully",
        "patient": patient
    }


# =====================================================
# TASK 8: UPDATE PATIENT DETAILS
# METHOD: PUT
# URL: /patients/{patient_id}
# PATH PARAMETER + REQUEST BODY
# =====================================================

@app.put("/patients/{patient_id}")
def update_patient(

    patient_id: int,

    updated_data: dict = Body(...)

):

    # Search patient using ID
    for patient in patients:

        if patient["id"] == patient_id:

            # Update patient details
            patient.update(updated_data)

            # Do not allow patient ID to change
            patient["id"] = patient_id

            return {
                "message": "Patient updated successfully",
                "patient": patient
            }

    # If patient ID does not exist
    raise HTTPException(
        status_code=404,
        detail=f"Patient with ID {patient_id} not found"
    )


# =====================================================
# TASK 9: DELETE PATIENT
# METHOD: DELETE
# URL: /patients/{patient_id}
# PATH PARAMETER
# =====================================================

@app.delete("/patients/{patient_id}")
def delete_patient(patient_id: int):

    # Search patient using ID
    for index, patient in enumerate(patients):

        if patient["id"] == patient_id:

            # Remove patient from the list
            deleted_patient = patients.pop(index)

            return {
                "message": "Patient deleted successfully",
                "patient": deleted_patient
            }

    # If patient ID does not exist
    raise HTTPException(
        status_code=404,
        detail=f"Patient with ID {patient_id} not found"
    )


# =====================================================
# END OF HOSPITAL MANAGEMENT SYSTEM BACKEND
# =====================================================

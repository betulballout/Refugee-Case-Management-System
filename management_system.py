from datetime import date, datetime
from refugee import Refugee
from staff import Staff
from service_request import ServiceRequest
import json 

class ManagementSystem :

    def __init__(self):
        self.refugees = {}
        self.staffs = {}
        self.service_requests = {}
        self._last_updated_time = datetime.now()

    def update_last_updated_time(self):
        self._last_updated_time = datetime.now()    
        
    def add_staff(self, staff):
        if staff is None:
            raise ValueError("Staff cannot be None.") 
        if staff.person_id in self.staffs or staff.person_id in self.refugees:
            raise ValueError("User already exists.")
        self.staffs[staff.person_id] = staff  

    def add_refugee(self, refugee):
        if refugee is None:
            raise ValueError("Refugee cannot be None.")
        if refugee.person_id in self.refugees or refugee.person_id in self.staffs:
            raise ValueError("User already exists.")
        self.refugees[refugee.person_id]= refugee  

    def delete_refugee(self, person_id):
        if person_id not in self.refugees:
            raise ValueError("Refugee ID does not exist.")

        del self.refugees[person_id]
        self.update_last_updated_time()
        return "Refugee deleted successfully."

    def delete_staff(self, person_id):
        if person_id not in self.staffs:
            raise ValueError("Staff ID does not exist.")   
        del self.staffs[person_id]
        self.update_last_updated_time()
        return("Staff deleted successfully.")

    def view_refugee_profile(self, person_id):
        if person_id not in self.refugees :
            raise ValueError("Refugee ID does not exist.")
        return self.refugees[person_id].view_profile()

    def view_staff_profile(self, person_id):
        if person_id not in self.staffs:
            raise ValueError("Staff ID does not exist.")
        return self.staffs[person_id].view_profile()


    def add_service_request(self, service_request):
        if service_request is None:
            raise ValueError("Service request cannot be None.")

        if service_request.request_id in self.service_requests:
            raise ValueError("Service request already exists.")

        self.service_requests[service_request.request_id] = service_request
        self.update_last_updated_time()
        return "Service request added successfully."


    def view_service_request(self, request_id):
        if request_id not in self.service_requests:
            raise ValueError("Request ID does not exist.")
        return str(self.service_requests[request_id])

    def update_service_request_status(self, request_id, request_status):
        if request_id not in self.service_requests:
            raise ValueError("Request ID does not exist.")

        valid_statuses = (
        "Approved",
        "Cancelled",
        "Under Assessment",
        )

        if request_status not in valid_statuses:
            raise ValueError("Invalid request status.")

        service_request = self.service_requests[request_id]
        service_request.request_status = request_status
        service_request.update_last_updated_time()
        self.update_last_updated_time()
        return f"Request status updated to {request_status}."


    def specify_service_type(self, service_type, request_id):
        if request_id not in self.service_requests:
            raise ValueError("Request ID does not exist.")
        valid_service_types = (
            "consultation",
            "medical aid",
            "financial aid",
            "petition support",
        )
        if service_type not in valid_service_types:
            raise ValueError("Invalid service type.")
        
        request = self.service_requests[request_id]
        request.service_type = service_type
        request.update_last_updated_time()
        self.update_last_updated_time()
        return "Service type updated successfully."

    def specify_request_urgency(self, request_urgency, request_id):
        if request_id not in self.service_requests:
            raise ValueError("Request ID does not exist.")

        valid_request_urgencies = (
            "Critical",
            "High",
            "Medium",
            "Low",
            )

        if request_urgency not in valid_request_urgencies:
            raise ValueError("Invalid request urgency.")

        request = self.service_requests[request_id]
        request.request_urgency = request_urgency
        request.update_last_updated_time()
        self.update_last_updated_time()
        return "Request urgency updated successfully."

    def assign_staff_to_request(self, person_id, request_id):
        if person_id not in self.staffs:
            raise ValueError("Staff ID does not exist.")
        if request_id not in self.service_requests:
            raise ValueError("Request ID does not exist.")
        self.service_requests[request_id].assigned_staff = self.staffs[person_id]
        request = self.service_requests[request_id]
        request.assigned_staff = self.staffs[person_id]
        request.update_last_updated_time()
        self.update_last_updated_time()
        return "Staff assigned to the request successfully."

    def notify_refugee(self, request_id):
        if request_id not in self.service_requests:
            raise ValueError("Request ID does not exist.")
        refugee = self.service_requests[request_id].refugee
        return f"Notification sent to {refugee.full_name} regarding the status of their service request."

    def track_request_status(self, request_id):
        if request_id not in self.service_requests:
            raise ValueError("Request ID does not exist.")
        return self.service_requests[request_id].request_status
    
    def find_refugee_by_id(self, person_id):
        if person_id not in self.refugees:
            raise ValueError("Refugee ID does not exist.")
        return self.refugees[person_id].view_refugee_profile()

    def find_staff_by_id(self, person_id):
        if person_id not in self.staffs:
            raise ValueError("Staff ID does not exist.")
        return self.staffs[person_id].view_staff_profile()

    def find_service_request_by_id(self, request_id):
        if request_id not in self.service_requests:
            raise ValueError("Request ID does not exist.")
        return self.service_requests[request_id]

    def generate_detailed_report(self):
        report = "Refugee Case Management System Detailed Report\n"
        report += "Service Requests:\n"
        for request in self.service_requests.values():
            report += f"Request ID: {request.request_id}, Refugee: {request.refugee.full_name}, Service Type: {request.service_type}, Urgency: {request.request_urgency}, Status: {request.request_status}\n"
        return report

    def generate_report(self):
        requests = self.service_requests.values()
        report = "Refugee Case Management System Report\n"
        report += (
            f"Approved Requests: "
            f"{len([req for req in requests if req.request_status == 'Approved'])}\n"
            )
        requests = self.service_requests.values()
        report += (
            f"Under Assessment Requests: "
            f"{len([req for req in requests if req.request_status == 'Under Assessment'])}\n"
            )
        requests = self.service_requests.values()
        report += (
            f"Cancelled Requests: "
            f"{len([req for req in requests if req.request_status == 'Cancelled'])}\n"
            )
        return report



    def save_to_json(self, filename):
        refugees_data = []
        for refugee in self.refugees.values():
            refugees_data.append(refugee.to_dict())
            staffs_data = []

        for staff in self.staffs.values():
                staffs_data.append(staff.to_dict())
                service_requests_data = []

        for service_request in self.service_requests.values():
                service_requests_data.append(service_request.to_dict())

                data = {
                     "refugees": refugees_data,
                       "staffs": staffs_data,
                       "service_requests": service_requests_data
                       }
                with open(filename, "w", encoding="utf-8") as file:
                    json.dump(data, file, indent=4)

    def load_from_json(self, filename):
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            self.refugees.clear()
            self.staffs.clear()
            self.service_requests.clear()
            for refugee_data in data["refugees"]:
                dob = date.fromisoformat(refugee_data["date_of_birth"])
                refugee = Refugee(
                    refugee_data["person_id"],
                    refugee_data["full_name"],
                    dob,
                    refugee_data["citizenship"],
                    refugee_data["email_address"],
                    refugee_data["phone_number"],
                      )
                refugee.vulnerabilities = refugee_data.get(
                    "vulnerabilities",[]
        )
                self.refugees[refugee.person_id] = refugee
                for staff_data in data["staffs"]:
                    dob = date.fromisoformat(staff_data["date_of_birth"])

        staff = Staff(
            staff_data["person_id"],
            staff_data["full_name"],
            dob,
            staff_data["citizenship"],
            staff_data["email_address"],
            staff_data["phone_number"],
            staff_data["position"],
            staff_data["branch"],
        )

        self.staffs[staff.person_id] = staff
        highest_request_id = 0

        for request_data in data["service_requests"]:
            refugee_id = request_data["refugee_id"]
            refugee = self.refugees[refugee_id]

            service_request = ServiceRequest(
                refugee,
                request_data["service_type"],
                request_data["request_urgency"],
                )

            service_request.request_id = request_data["request_id"]
            service_request.request_status = request_data["request_status"]
            service_request._creation_date = datetime.fromisoformat(
                request_data["creation_date"]
                )
            last_updated_time = request_data.get("last_updated_time")
            if last_updated_time is not None:
                service_request._last_updated_time = datetime.fromisoformat(
                    last_updated_time
                    )
            else:
                service_request._last_updated_time = None
                assigned_staff_id = request_data.get("assigned_staff_id")
            if assigned_staff_id is not None:
                service_request.assigned_staff = self.staffs[assigned_staff_id]
            else:
                service_request.assigned_staff = None

        self.service_requests[
            service_request.request_id
        ] = service_request

        highest_request_id = max(
            highest_request_id,
            service_request.request_id
        )
        ServiceRequest.next_request_id = highest_request_id + 1

  
           

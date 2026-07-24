from refugee import Refugee
from staff import Staff
from datetime import date, datetime, time
from service_request import ServiceRequest

class ManagementSystem :

    def __init__(self):
        self.refugees = {}
        self.staffs = {}
        self.service_requests = {}
        self.last_updated_time = datetime.now()

    def update_last_updated_time(self):
        self._last_updated_time = datetime.now()    

    def add_staff(self, staff):
        if not staff is None:
            raise ValueError("user already exist.")
        
        self.staffs[staff.id]= staff

    def add_service_request(self, service_request):
        if service_request is None:
            raise ValueError("Service Request cannot be None.")
        if service_request.request_id in self.service_requests:
            raise ValueError("Service request already recieved.")
        self.service_requests[service_request.request_id]= service_request
        

    def add_staff(self, staff):
        if staff is None:
            raise ValueError("Staff cannot be None.") 
        if staff.person_id in self.staffs or staff.person_id in self.refugees:
            raise ValueError("user already exists.")
        self.staffs[staff.person_id] = staff  

    def add_refugee(self, refugee):
        if refugee is None:
            raise ValueError("Refugee cannot be None.")
        if refugee.person_id in self.refugees or refugee.person_id in self.staffs:
            raise ValueError("User already exists.")
        self.refugees[refugee.person_id]= refugee  

    def delete_account(self, person_id):
        if not person_id in self.refugees or person_id in self.staffs:
            raise ValueError("Person ID is not exists.")
        self.refugees[person_id].delete_account()
        self.staffs[person_id].delete_account()

    def view_profile(self, person_id):
        if not person_id in self.refugees or person_id in self.staffs:
            raise ValueError("Person ID is not exists.")
        self.refugees[person_id].delete_account()
        self.staffs[person_id].delete_account()

    def add_service_request(self, service_request):
        if service_request is None:
            raise ValueError("Service request cannot be None.")

        if service_request.request_id in self.service_requests:
            raise ValueError("Service request already exists.")

            self.service_requests[service_request.request_id] = service_request
            self.update_last_updated_time()
            return "Service request added successfully."

    def  view_service_request(self, request_id):
        if not request_id in self.service_requests:
            raise ValueError("Request ID is not exists.")
        return self.service_requests[request_id].view_service_request()

    def update_service_request_status(self, request_id, request_status):
        if request_id not in self.service_requests:
            raise ValueError("Request ID does not exists.")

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
        return "Service type updated successfully."

    def specify_request_urgency(self, request_urgency, request_id):
        if request_id not in self.service_requests:
            raise ValueError("Request ID is not exists.")
        valid_request_urgency =(
                "Critical",
                "High",
                "Medium",
                "low",
            )
        if request_urgency not in valid_request_urgency:
                raise ValueError("Invalid request urgency.")
        urgency = self.request_urgency[request_id]
        self.request_urgency = request_urgency
        urgency.update_last_updated_time()
        raise ValueError("Invalid request urgency.")

    def assign_staff_to_request(self, staff_id, request_id):
        if not staff_id in self.staffs:
            raise ValueError("Staff ID is not exists.")
        if not request_id in self.service_requests:
            raise ValueError("Request ID is not exists.")
        self.service_requests[request_id].assigned_staff = self.staffs[staff_id]
        self.update_last_updated_time()
        return "Staff assigned to the request successfully."

    def notify_refugee(self, request_id):
        if not request_id in self.service_requests:
            raise ValueError("Request ID is not exists.")
        refugee = self.service_requests[request_id].refugee
        return f"Notification sent to {refugee.full_name} regarding the status of their service request."

    def track_request_status(self, request_id):
        if not request_id in self.service_requests:
            raise ValueError("Request ID is not exists.")
        return self.service_requests[request_id].status
    
    def find_refugee_by_id(self, person_id):
        if not person_id in self.refugees:
            raise ValueError("Refugee ID is not exists.")
        return self.refugees[person_id].view_profile()

    def find_staff_by_id(self, person_id):
        if not person_id in self.staffs:
            raise ValueError("Staff ID is not exists.")
        return self.staffs[person_id].view_profile()

    def find_service_request_by_id(self, request_id):
        if not request_id in self.service_requests:
            raise ValueError("Request ID is not exists.")
        return self.service_requests[request_id].view_request()

    def generate_report(self):
        report = "Refugee Case Management System Report\n"
        report += f"Approved Requests: {len([req for req in self.service_requests.values() if req.status == 'Approved'])}\n"
        report += f"Under Assessment Requests: {len([req for req in self.service_requests.values() if req.status == 'Under Assessment'])}\n"
        report += f"Rejected Requests: {len([req for req in self.service_requests.values() if req.status == 'Rejected'])}\n"
        report += f"Total Refugees: {len(self.refugees)}\n"
        report += f"Total Staffs: {len(self.staffs)}\n"
        report += f"Total Service Requests: {len(self.service_requests)}\n"
        return report

    def generate_detailed_report(self):
        report = "Refugee Case Management System Detailed Report\n"
        report += "Service Requests:\n"
        for request in self.service_requests.values():
            report += f"Request ID: {request.request_id}, Refugee: {request.refugee.full_name}, Service Type: {request.service_type}, Urgency: {request.request_urgency}, Status: {request.status}\n"
        return report
    
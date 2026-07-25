from datetime import datetime


class ServiceRequest:
    next_request_id = 1

    def __init__(self, refugee, service_type, request_urgency):
        self.request_id = ServiceRequest.next_request_id
        ServiceRequest.next_request_id += 1

        self.refugee = refugee
        self.service_type = service_type
        self.request_urgency = request_urgency
        self.request_status = "Pending"
        self._creation_date = datetime.now()
        self._last_updated_time = None
        self.assigned_staff = None

    @property
    def creation_date(self):
        return self._creation_date

    @property
    def last_updated_time(self):
        return self._last_updated_time

    def update_last_updated_time(self):
        self._last_updated_time = datetime.now()

    def update_request(self, service_type=None, request_urgency=None):
        if self.status != "Pending":
            return "Only pending requests can be updated."

        if service_type is None and request_urgency is None:
            return "No changes were provided."

        if service_type is not None:
            self.service_type = service_type

        if request_urgency is not None:
            self.request_urgency = request_urgency

        self.update_last_updated_time()
        return "Request updated successfully."

    def cancel_request(self):
        if self.request_status != "Pending":
            return "Only pending requests can be cancelled."

        self.request_status = "Cancelled"
        self.update_last_updated_time()
        return "Request cancelled successfully."

    def view_request(self):
        return str(self)

    def __str__(self):
        last_updated = (
            self.last_updated_time.strftime("%Y-%m-%d %H:%M:%S")
            if self.last_updated_time
            else "Never"
        )

        return (
            f"Request ID: {self.request_id}\n"
            f"Refugee's name: {self.refugee.full_name}\n"
            f"Service Type: {self.service_type}\n"
            f"Request Urgency: {self.request_urgency}\n"
            f"Status: {self.request_status}\n"
            f"Creation Date: {self.creation_date.strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"Last Updated: {last_updated}"
        )

    def to_dict(self):
        return {
            "request_id": self.request_id,
            "person_id": self.person_id,
            "service_type": self.service_type,
            "request_urgency": self.request_urgency,
            "request_status": self.request_status,
            "creation_date": self.creation_date.isoformat(),
            "last_updated_time":(
                self._last_updated_time.isoformat()
                if self._last_updated_time is not None
                else None
                ),
            "assigned_staff":(
                self.assigned_staff.person_id
                if self.assigned_staff is not None
                else None
                ),
                }
    
     
        
        
    
from refugee import Refugee
from staff import Staff
from service_request import ServiceRequest
from datetime import date
from management_system import ManagementSystem


management_system = ManagementSystem()

refugee1 = Refugee(
    1,
    "John Doe",
    date(2000, 11, 25),
    "Syria",
    "john@tr.com",
    "72626267"
)

staff1 = Staff(
    2,
    "Betul Bal",
    date(1990, 11, 25),
    "Türkiye",
    "betul@tr.com",
    "872737373",
    "Protection Officer",
    "Istanbul"
)

service_request1 = ServiceRequest(
    refugee1,
    "consultation",
    "High",
)

management_system.add_refugee(refugee1)
management_system.add_staff(staff1)
management_system.add_service_request(service_request1)

print("Before update:")
print(service_request1)

print("Stored requests:", management_system.service_requests)
print("Stored request IDs:", management_system.service_requests.keys())

result = management_system.update_service_request_status(
    service_request1.request_id,
    "Approved"
)

print(result)

print("After update:")
print(service_request1)

result = management_system.specify_request_urgency(
    "Critical",
    service_request1.request_id,
)

print(result)
print(service_request1)

print(management_system.view_refugee_profile(refugee1.person_id))
print(management_system.view_staff_profile(staff1.person_id))

print(
    management_system.assign_staff_to_request(
        staff1.person_id,
        service_request1.request_id,
    )
)

print(
    management_system.track_request_status(
        service_request1.request_id
    )
)

print(management_system.generate_report())
print(management_system.generate_detailed_report())

print(management_system.delete_refugee(refugee1.person_id))
print(management_system.delete_staff(staff1.person_id))

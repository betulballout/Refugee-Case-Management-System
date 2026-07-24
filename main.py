from refugee import Refugee
from staff import Staff
from service_request import ServiceRequest
from management_system import ManagementSystem
from datetime import date


management_system = ManagementSystem()

refugee1 = Refugee(
    1,
    "John Doe",
    date(2000,11,25),
    "Syria",
    "john@tr.com",
    "72626267"
)

staff1 = Staff(
    2,
    "Betul Bal",
    date(1990,11,25),
    "Türkiye",
    "betul@tr.com",
    "872737373",
    "Protection Officer",
    "Istanbul"
)

ServiceRequest1 = ServiceRequest(
    refugee1,
    "consultation",
    "High",

)

management_system.add_refugee(refugee1)
management_system.add_staff(staff1)

print("Before update:")
print(ServiceRequest1)

result = management_system.update_service_request_status(
    ServiceRequest1.request_id,
    "Approved"
)

print(result)
print(management_system.generate_report())






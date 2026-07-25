from person import Person

class Refugee(Person):
    def __init__(
        self,
        person_id,
        full_name,
        date_of_birth,
        citizenship,
        email_address,
        phone_number,
    ):
        super().__init__(
            person_id,
            full_name,
            date_of_birth,
            citizenship,
            email_address,
            phone_number,
        )

        self.vulnerabilities = []

    @property
    def vulnerabilities(self):
        return self._vulnerabilities
    
    @vulnerabilities.setter
    def vulnerabilities(self, value):
        if not isinstance(value, list):
            raise TypeError("Vulnerabilities must be a list.")
        for vulnerability in value:
            if not isinstance(vulnerability, str):
                raise TypeError("Each vulnerability must be a string.")
        self._vulnerabilities = [v.strip() for v in value if v.strip()]


    def __str__(self):
        vulnerabilities = (
            ", ".join(self.vulnerabilities)
            if self.vulnerabilities
            else "None"
            )
        return (
            f"{super().__str__()}\n"
            f"Vulnerabilities: {vulnerabilities}"
            )  
    
    def add_vulnerability(self, vulnerability):
        if vulnerability not in self.vulnerabilities:
            self.vulnerabilities.append(vulnerability)
            return "Vulnerability added successfully."
        return "This vulnerability already exists."

    def remove_vulnerability(self, vulnerability):
        if vulnerability in self.vulnerabilities:
            self.vulnerabilities.remove(vulnerability)
            return "Vulnerability removed successfully."
        return "Vulnerability not found."

    def update_vulnerabilities(self, vulnerabilities):
        if not isinstance(vulnerabilities, list):
            raise TypeError("Vulnerabilities must be a list.")
        for vulnerability in vulnerabilities:
            if not isinstance(vulnerability, str):
                raise TypeError("Each vulnerability must be a string.")
        self.vulnerabilities = [v.strip() for v in vulnerabilities if v.strip()]
        return "Vulnerabilities updated successfully."


    def to_dict(self):
        data = super().to_dict()
        data["vulnerabilities"] = self.vulnerabilities
        return data     

    
        


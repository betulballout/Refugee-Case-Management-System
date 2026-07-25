from person import Person

class Staff(Person):
    def __init__(self, 
                 person_id, 
                 full_name, 
                 date_of_birth, 
                 citizenship,
                 email_address, 
                phone_number,
                 position, 
                 branch,
                 ):

        super().__init__(person_id,
                         full_name, 
                         date_of_birth, 
                         citizenship, 
                         email_address, 
                         phone_number,
                         )

        self.position = position
        self.branch = branch

    @property
    def position(self):
        return self._position

    @position.setter
    def position(self, value):
        if not isinstance(value, str):
            raise TypeError("Position must be a string.")
        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("Position cannot be empty.")
        self._position = cleaned_value

    @property
    def branch(self):
        return self._branch

    @branch.setter
    def branch(self, value):
        if not isinstance(value, str):
            raise TypeError("Branch must be a string.") 
        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("Branch cannot be empty.")
        self._branch = cleaned_value  

    def __str__(self):
        return (
            f"{super().__str__()}\n"
            f"Position: {self.position}\n"
            f"Branch: {self.branch}"
            )    

    def update_work_details(self, position = None, branch = None):
        if position is not None:
            self.position = position
        if branch is not None:
            self.branch = branch
        return "Work details updated successfully."

    def to_dict(self):
        data = super().to_dict()
        data["position"] = self.position
        data["branch"] = self.branch
        return data
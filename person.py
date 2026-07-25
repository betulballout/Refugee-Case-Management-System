from abc import ABC 
from datetime import datetime, date

class Person(ABC):
    def __init__(self,
                 person_id, 
                 full_name, 
                 date_of_birth, 
                 citizenship, 
                 email_address, 
                 phone_number
                 ):

        if not isinstance(person_id, int):
            raise TypeError("Person ID must be an integer.")
        if  person_id <= 0:
            raise ValueError("Person ID must be a positive integer.")
        

        self._id = person_id
        self.full_name = full_name
        self.date_of_birth = date_of_birth
        self.citizenship = citizenship
        self.email_address = email_address
        self.phone_number = phone_number
        self._last_visit = None

    @property
    def person_id(self):
        return self._id

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value):
        if not isinstance (value, str):
            raise TypeError("Full Name must be a string.")
        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("Full Name cannot be empty.")
        self._full_name = cleaned_value

    @property
    def date_of_birth(self):
        return self._date_of_birth

    @date_of_birth.setter
    def date_of_birth(self, value):
        if not isinstance(value, date):
            raise TypeError("Date of birth must be a date object.")
        if value > date.today():
            raise ValueError("Date of birth cannot be in the future.")
        self._date_of_birth = value

    @property
    def citizenship(self):
        return self._citizenship    

    @citizenship.setter
    def citizenship(self, value):
        if not isinstance(value, str):
            raise TypeError("Citizenship must be a string.")
        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("Citizenship cannot be empty.")
        self._citizenship = cleaned_value

    @property
    def email_address(self):
        return self._email_address

    @email_address.setter
    def email_address(self, value):
        if not isinstance(value, str):
            raise TypeError("Email address must be a string.")
        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("Email address cannot be empty.")
        if "@" not in cleaned_value:
            raise ValueError("Invalid email address.")
        self._email_address = cleaned_value

    @property
    def phone_number(self):
        return self._phone_number

    @phone_number.setter
    def phone_number(self, value):
        if not isinstance(value, str):
            raise TypeError("Phone number must be a string.")
        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("Phone number cannot be empty.")
        self._phone_number = cleaned_value
  

    def __str__(self):
        return(
            f"ID: {self.person_id}\n"
            f"Full Name: {self.full_name}\n"
            f"Date of Birth: {self.date_of_birth}\n"
            f"Citizenship: {self.citizenship}\n"
            f"Email address: {self.email_address}\n"
            f"Phone Number: {self.phone_number}\n"
            f"Last Visit: {self.last_visit}"
        )
    
    def view_profile(self):
        self.update_last_visit()
        return str(self)

    @property
    def last_visit(self):
        return self._last_visit

    def update_last_visit(self):
        self._last_visit = datetime.now()

    def update_contact_info(self, email_address, phone_number):
            self.email_address = email_address
            self.phone_number = phone_number
    
    def update_personal_info(self, full_name, date_of_birth, citizenship):
            self.full_name = full_name
            self.date_of_birth = date_of_birth
            self.citizenship = citizenship

    def to_dict(self):
        return {
            "personal_id": self.personal_id,
            "full_name": self.full_name,
            "date_of_birth": self.date_of_birth.isoformat(),
            "citizenship": self.citizenship,
            "email_address": self.email_address,
            "phone_number": self.phone_number,
        }       
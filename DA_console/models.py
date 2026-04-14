# from django.db import models
# from datetime import datetime
#
#
# class Category(models.Model):
#     primary_specialization = models.CharField(max_length=100)
#
#     def __str__(self):
#         return self.primary_specialization
# class Sub_Category(models.Model):
#     category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name='subcategories')
#     sub_specialization = models.CharField(max_length=100)
#
#     def __str__(self):
#         return self.sub_specialization
#
#
# class Doctor_Information(models.Model):
#     Doctor_Code = models.CharField(max_length=50, null=True, blank=True)
#     Full_Name = models.CharField(max_length=200)
#     Gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other'), ])
#     Date_of_Birth = models.DateField(null=True, blank=True)
#     About_Doctor = models.TextField(blank=True, null=True)
#     image = models.ImageField(upload_to="")
#     # Primary_Specialization = models.CharField(max_length=100)
#     # Sub_Specialization = models.CharField(max_length=255, blank=True, null=True)
#
#
#     category = models.ForeignKey(Category, on_delete=models.CASCADE,null=True,blank=True)
#     sub_category = models.ForeignKey(Sub_Category, on_delete=models.CASCADE,null=True,blank=True)
#     Department = models.CharField(max_length=100)
#     Qualifications = models.CharField(max_length=255,choices=[('MBBS', 'MBBS'), ('MD', 'MD'), ('MS', 'MS'), ('DM', 'DM'), ])
#     Years_of_Experience = models.PositiveIntegerField(null=True, blank=True)
#     Medical_Registration_Number = models.CharField(max_length=100,blank=True, null=True )
#     Medical_Council_Name = models.CharField(max_length=100, choices=[('State', 'State'), ('National', 'National'), ])
#     Official_Email = models.EmailField(unique=True)
#     Mobile_Number = models.CharField(max_length=15, blank=True, null=True)
#     Alternate_Contact_Number = models.CharField(max_length=15, blank=True, null=True)
#     Consultation_Languages = models.CharField(max_length=255)
#     Emergency_Contact = models.CharField(max_length=15, blank=True, null=True)
#     Employment_Type = models.CharField(max_length=20, choices=[('Full-time', 'Full-time'), ('Visiting', 'Visiting'),('Consultant', 'Consultant'), ])
#     Hospital_Name = models.CharField(max_length=200)
#     Branch = models.CharField(max_length=200,default='General')
#     Room_Number = models.CharField(max_length=50)
#     Shift_Timings = models.CharField(max_length=100)
#     On_Call_Availability = models.BooleanField(default=False)
#
#     def __str__(self):
#         return self.Doctor_Code



from django.db import models
from datetime import date

class Category(models.Model):
    primary_specialization = models.CharField(max_length=100)

    def __str__(self):
        return self.primary_specialization
class Sub_Category(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name='subcategories')
    sub_specialization = models.CharField(max_length=100)

    def __str__(self):
        return self.sub_specialization

class Category1(models.Model):
    qualification_options = models.CharField(max_length=50, null=True, blank=True)
    def __str__(self):
        return self.qualification_options

class Sub_Category1(models.Model):
    category1 = models.ForeignKey(Category1, on_delete=models.CASCADE, related_name='subcategories1')
    department = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return self.department

class Doctor_Information(models.Model):
    Employee_id=models.CharField(max_length=10,null=True,blank=True)
    full_name=models.CharField(max_length=100,null=True,blank=True)
    gender = models.CharField(max_length=10,null=True,blank=True)
    date_of_birth=models.DateField(null=True,blank=True,default=date.today)
    profile_image=models.ImageField(null=True,blank=True)
    About_doctor=models.TextField()

    category = models.ForeignKey(Category, on_delete=models.CASCADE,null=True,blank=True)
    sub_category = models.ForeignKey(Sub_Category, on_delete=models.CASCADE,null=True,blank=True)

    category1 = models.ForeignKey(Category1, on_delete=models.CASCADE, null=True, blank=True)
    sub_category1 = models.ForeignKey(Sub_Category1, on_delete=models.CASCADE, null=True, blank=True)

    years_of_experience=models.IntegerField(null=True,blank=True)
    medical_registration_number=models.CharField(max_length=50,null=True,blank=True)
    medical_council_name_choices=[('State','State'),('National','National')]
    medical_council_name=models.CharField(max_length=50,choices=medical_council_name_choices)
    official_email=models.EmailField(max_length=30,null=True,blank=True)
    mobile_number=models.CharField(max_length=15,null=True,blank=True)
    alternate_number=models.CharField(max_length=15,null=True,blank=True)
    consultation_languages=models.CharField(max_length=100,null=True,blank=True)
    emergency_contact_number=models.CharField(max_length=15,null=True,blank=True)
    employement_type_choices=[('Full-time','Full-time'),('Consultant','Consultant'),('Visiting','Visiting')]
    Employment_type=models.CharField(max_length=50,choices=employement_type_choices)
    hospital_name=models.CharField(max_length=100,null=True,blank=True)
    location=models.CharField(max_length=100,null=True,blank=True)
    Room_number=models.CharField(max_length=10,null=True,blank=True)
    shift_timings=models.CharField(max_length=50,null=True,blank=True)
    on_call_availability_choices=[('Yes','Yes'),('No','No')]
    on_call_availability=models.CharField(max_length=10,choices=on_call_availability_choices)

    def __str__(self):
        return self.full_name
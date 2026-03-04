from django.db import models


class Person(models.Model):
    PERSON_TYPE_CHOICES = [
        ('TLT', 'TLT (Expatriate)'),
        ('Staff', 'Staff'),
        ('Dependent', 'Dependent'),
        ('CDH', 'CDH'),
    ]

    LOCATION_CHOICES = [
        ('Ashgabat', 'Ashgabat'),
        ('Kiyanly', 'Kiyanly'),
        ('Offshore', 'Offshore'),
    ]

    FAMILY_STATUS_CHOICES = [
        ('Married Accompanied', 'Married Accompanied'),
        ('Married Unaccompanied', 'Married Unaccompanied'),
        ('Single', 'Single'),
    ]

    staff_id = models.CharField(max_length=20)
    name = models.CharField(max_length=255)
    person_type = models.CharField(max_length=20, choices=PERSON_TYPE_CHOICES)
    position = models.CharField(max_length=255, blank=True)
    work_location = models.CharField(max_length=50, choices=LOCATION_CHOICES)
    home_address = models.CharField(max_length=255, blank=True)
    work_regime = models.CharField(max_length=20, blank=True)
    family_status = models.CharField(max_length=50, choices=FAMILY_STATUS_CHOICES, blank=True)
    related_staff = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='dependents')

    # Personal Information
    date_of_birth = models.DateField(null=True, blank=True, verbose_name='Date of Birth')

    # Turkmenistan Contact
    address_turkmenistan = models.TextField(blank=True, verbose_name='Address in Turkmenistan')
    phone_turkmenistan = models.CharField(max_length=50, blank=True, verbose_name='TM Phone Number')

    # Malaysia Contact
    address_malaysia = models.TextField(blank=True, verbose_name='Permanent Address in Malaysia')
    phone_malaysia = models.CharField(max_length=50, blank=True, verbose_name='Phone Number in Malaysia')

    # Next of Kin Information
    next_of_kin_name = models.CharField(max_length=255, blank=True, verbose_name='Next of Kin Name')
    next_of_kin_relationship = models.CharField(max_length=100, blank=True, verbose_name='Relationship')
    next_of_kin_address = models.TextField(blank=True, verbose_name='Next of Kin Address')
    next_of_kin_phone = models.CharField(max_length=50, blank=True, verbose_name='Next of Kin Phone')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.person_type})"

    class Meta:
        ordering = ['name']


class DailyStatus(models.Model):
    STATUS_CHOICES = [
        ('IN', 'In Turkmenistan'),
        ('OUT', 'Out (AL/OPL/DOC)'),
        ('OBT', 'Overseas Business Trip'),
        ('DBT', 'Domestic Business Trip'),
        ('T', 'Travel Day'),
        ('NWP', 'No Work Permit'),
    ]

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='daily_statuses')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.person.name} - {self.date} - {self.status}"

    class Meta:
        ordering = ['-date']
        unique_together = ['person', 'date']
        verbose_name_plural = 'Daily Statuses'

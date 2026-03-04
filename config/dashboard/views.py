from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.db.models import Count, Q
from django.utils import timezone
from datetime import date
import csv
from .models import Person, DailyStatus
from .forms import PersonForm, DailyStatusForm


def dashboard(request):
    today = date.today()

    # Get counts by person type
    total_persons = Person.objects.count()
    tlt_count = Person.objects.filter(person_type='TLT').count()
    staff_count = Person.objects.filter(person_type='Staff').count()
    dependent_count = Person.objects.filter(person_type='Dependent').count()
    cdh_count = Person.objects.filter(person_type='CDH').count()

    # Get today's status counts
    today_statuses = DailyStatus.objects.filter(date=today)
    in_count = today_statuses.filter(status='IN').count()
    out_count = today_statuses.filter(status='OUT').count()
    obt_count = today_statuses.filter(status='OBT').count()
    dbt_count = today_statuses.filter(status='DBT').count()

    # Get counts by location
    ashgabat_count = Person.objects.filter(work_location='Ashgabat').count()
    kiyanly_count = Person.objects.filter(work_location='Kiyanly').count()
    offshore_count = Person.objects.filter(work_location='Offshore').count()

    # Recent persons added
    recent_persons = Person.objects.order_by('-created_at')[:5]

    context = {
        'today': today,
        'total_persons': total_persons,
        'tlt_count': tlt_count,
        'staff_count': staff_count,
        'dependent_count': dependent_count,
        'cdh_count': cdh_count,
        'in_count': in_count,
        'out_count': out_count,
        'obt_count': obt_count,
        'dbt_count': dbt_count,
        'ashgabat_count': ashgabat_count,
        'kiyanly_count': kiyanly_count,
        'offshore_count': offshore_count,
        'recent_persons': recent_persons,
    }
    return render(request, 'dashboard/dashboard.html', context)


def person_list(request):
    persons = Person.objects.all()
    person_type = request.GET.get('type')
    location = request.GET.get('location')

    if person_type:
        persons = persons.filter(person_type=person_type)
    if location:
        persons = persons.filter(work_location=location)

    return render(request, 'dashboard/person_list.html', {'persons': persons})


def person_create(request):
    if request.method == 'POST':
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('person_list')
    else:
        form = PersonForm()
    return render(request, 'dashboard/person_form.html', {'form': form, 'title': 'Add Person'})


def person_edit(request, pk):
    person = get_object_or_404(Person, pk=pk)
    if request.method == 'POST':
        form = PersonForm(request.POST, instance=person)
        if form.is_valid():
            form.save()
            return redirect('person_list')
    else:
        form = PersonForm(instance=person)
    return render(request, 'dashboard/person_form.html', {'form': form, 'title': 'Edit Person'})


def person_delete(request, pk):
    person = get_object_or_404(Person, pk=pk)
    if request.method == 'POST':
        person.delete()
        return redirect('person_list')
    return render(request, 'dashboard/person_confirm_delete.html', {'person': person})


def status_list(request):
    statuses = DailyStatus.objects.select_related('person').all()[:100]
    return render(request, 'dashboard/status_list.html', {'statuses': statuses})


def status_create(request):
    if request.method == 'POST':
        form = DailyStatusForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('status_list')
    else:
        form = DailyStatusForm()
    return render(request, 'dashboard/status_form.html', {'form': form, 'title': 'Add Daily Status'})


def status_edit(request, pk):
    status = get_object_or_404(DailyStatus, pk=pk)
    if request.method == 'POST':
        form = DailyStatusForm(request.POST, instance=status)
        if form.is_valid():
            form.save()
            return redirect('status_list')
    else:
        form = DailyStatusForm(instance=status)
    return render(request, 'dashboard/status_form.html', {'form': form, 'title': 'Edit Status'})


def location_map(request):
    # Location coordinates for Turkmenistan
    locations = [
        {
            'name': 'Ashgabat',
            'lat': 37.9601,
            'lng': 58.3261,
            'count': Person.objects.filter(work_location='Ashgabat').count(),
            'color': '#0d6efd',
        },
        {
            'name': 'Kiyanly',
            'lat': 39.4833,
            'lng': 53.0167,
            'count': Person.objects.filter(work_location='Kiyanly').count(),
            'color': '#198754',
        },
        {
            'name': 'Offshore',
            'lat': 39.7000,
            'lng': 52.8000,
            'count': Person.objects.filter(work_location='Offshore').count(),
            'color': '#0dcaf0',
        },
    ]
    return render(request, 'dashboard/map.html', {'locations': locations})


def embassy_report(request):
    """Malaysian Embassy Report view"""
    # Get all staff (TLT) with their dependents
    staff_persons = Person.objects.filter(person_type='TLT').prefetch_related('dependents')
    return render(request, 'dashboard/embassy_report.html', {
        'staff_persons': staff_persons,
        'today': date.today(),
    })


def embassy_report_export(request):
    """Export Malaysian Embassy Report as CSV"""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="malaysian_embassy_report_{date.today()}.csv"'

    writer = csv.writer(response)
    writer.writerow([
        'Staff Name', 'DOB', 'Dependents Name', 'Address in Turkmenistan',
        'TM Phone Number', 'Permanent Address in Malaysia', 'Phone Number in Malaysia',
        'Next of Kin (Name/Relationship)', 'Address of Next of Kin', 'Next of Kin Phone'
    ])

    staff_persons = Person.objects.filter(person_type='TLT').prefetch_related('dependents')

    for staff in staff_persons:
        # Get dependents names
        dependents = staff.dependents.all()
        dependents_names = ', '.join([d.name for d in dependents]) if dependents else '-'

        # Next of kin info
        nok_info = f"{staff.next_of_kin_name} ({staff.next_of_kin_relationship})" if staff.next_of_kin_name else '-'

        writer.writerow([
            staff.name,
            staff.date_of_birth.strftime('%d/%m/%Y') if staff.date_of_birth else '-',
            dependents_names,
            staff.address_turkmenistan or '-',
            staff.phone_turkmenistan or '-',
            staff.address_malaysia or '-',
            staff.phone_malaysia or '-',
            nok_info,
            staff.next_of_kin_address or '-',
            staff.next_of_kin_phone or '-',
        ])

    return response

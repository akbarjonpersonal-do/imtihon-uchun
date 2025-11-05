from django.shortcuts import render

from django.shortcuts import render, get_object_or_404, redirect
from .models import Student, Reja
from django import forms

# 🔹 Form for adding new Reja
class RejaForm(forms.ModelForm):
    class Meta:
        model = Reja
        fields = ['sarlavha', 'batafsil', 'sana', 'bajarildi', 'student']

# 1) Hamma studentlar
def studentlar(request):
    students = Student.objects.all()
    return render(request, 'studentlar.html', {'studentlar': students})

# 2) Hamma rejalar
def rejalar(request):
    rejalar = Reja.objects.all()
    return render(request, 'rejalar.html', {'rejalar': rejalar})

# 3) Bajarilmagan rejalar
def bajarilmagan_rejalar(request):
    rejalar = Reja.objects.filter(bajarildi=False)
    return render(request, 'rejalar.html', {'rejalar': rejalar})

# 4) Kamida 3-kurs (bitiruvchilar)
def bitiruvchilar(request):
    students = Student.objects.filter(kurs__gte=3)
    return render(request, 'studentlar.html', {'studentlar': students})

# 5) Yoshi 20 dan katta talabalar
def kattalar(request):
    students = Student.objects.filter(yosh__gt=20)
    return render(request, 'studentlar.html', {'studentlar': students})

# 6) Tanlangan bitta talabaning rejasi
def talaba_rejalari(request, talaba_id):
    student = get_object_or_404(Student, id=talaba_id)
    rejalar = Reja.objects.filter(student=student)
    return render(request, 'rejalar.html', {'rejalar': rejalar, 'talaba': student})

# 7) Bitiruvchi talabalar rejasi
def bitiruvchilar_rejalari(request):
    rejalar = Reja.objects.filter(student__kurs__gte=3)
    return render(request, 'rejalar.html', {'rejalar': rejalar})

# 8) Rejani o‘chirish
def reja_ochir(request, pk):
    reja = get_object_or_404(Reja, pk=pk)
    reja.delete()
    return redirect('rejalar')

# 9) Reja qo‘shish
def reja_qoshish(request):
    if request.method == 'POST':
        form = RejaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('rejalar')
    else:
        form = RejaForm()
    return render(request, 'reja_qoshish.html', {'form': form})


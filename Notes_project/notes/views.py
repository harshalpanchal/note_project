from django.shortcuts import render, redirect, get_object_or_404
from .models import Notes
from .forms import NotesForm


def notes_list(request):
    notes = Notes.objects.all().order_by('-is_pinned', '-created_at')
    return render(request, 'notes_list.html', {'notes': notes})


def notes_create(request):
    if request.method == 'POST':
        form = NotesForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('notes_list')
    else:
        form = NotesForm()

    return render(request, 'notes_form.html', {
        'form': form,
        'page_title': 'Create Note'
    })


def notes_update(request, pk):
    note = get_object_or_404(Notes, pk=pk)

    if request.method == 'POST':
        form = NotesForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('notes_list')
    else:
        form = NotesForm(instance=note)

    return render(request, 'notes_form.html', {
        'form': form,
        'page_title': 'Update Note'
    })


def notes_delete(request, pk):
    note = get_object_or_404(Notes, pk=pk)

    if request.method == 'POST':
        note.delete()
        return redirect('notes_list')

    return render(request, 'notes_confirm_delete.html', {'note': note})


def notes_detail(request, pk):
    note = get_object_or_404(Notes, pk=pk)
    return render(request, 'notes_detail.html', {'note': note})
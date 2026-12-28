"""Les vues reçoivent une requête et renvoient une page ou une redirection."""

from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import ProjectForm, TaskForm
from .models import Project, Task, TaskHistory

# Noms affichés dans l'historique quand un champ est modifié.
FIELD_NAMES = {
    'project': 'projet',
    'title': 'titre',
    'description': 'description',
    'assigned_to': 'responsable',
    'status': 'statut',
    'priority': 'priorité',
    'deadline': 'date limite',
}


@login_required
def dashboard(request):
    # select_related charge aussi le projet et le responsable de chaque tâche.
    tasks = Task.objects.select_related('project', 'assigned_to')
    today = timezone.localdate()
    return render(request, 'dashboard.html', {
        'project_count': Project.objects.count(),
        'task_count': tasks.count(),
        'pending_count': tasks.filter(status='EN_ATTENTE').count(),
        'progress_count': tasks.filter(status='EN_COURS').count(),
        'finished_count': tasks.filter(status='TERMINEE').count(),
        'late_count': tasks.filter(deadline__lt=today).exclude(status='TERMINEE').count(),
        'recent_tasks': tasks.order_by('-created_at')[:6],
    })


@login_required
def project_list(request):
    projects = Project.objects.select_related('division', 'manager')
    search = request.GET.get('search', '').strip()
    if search:
        # Q permet de chercher dans plusieurs champs ; | signifie « ou ».
        projects = projects.filter(
            Q(name__icontains=search)
            | Q(description__icontains=search)
            | Q(division__name__icontains=search)
        )
    return render(request, 'projects/project_list.html', {'projects': projects, 'search': search})


@login_required
def project_form(request, pk=None):
    """Sans identifiant : ajouter. Avec un identifiant : modifier."""
    project = None
    title = 'Ajouter un projet'
    if pk is not None:
        project = get_object_or_404(Project, pk=pk)
        title = 'Modifier le projet'

    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form = ProjectForm(instance=project)

    return render(request, 'form.html', {
        'form': form,
        'title': title,
        'cancel_url': 'project_list',
    })


@login_required
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    # Ouvrir la page ne supprime rien : il faut confirmer avec le bouton.
    if request.method == 'POST':
        project.delete()
        return redirect('project_list')
    return render(request, 'confirm_delete.html', {
        'object': project,
        'type': 'projet',
        'cancel_url': 'project_list',
    })


@login_required
def task_list(request):
    tasks = Task.objects.select_related('project', 'assigned_to')
    search = request.GET.get('search', '').strip()
    status = request.GET.get('status', '').strip()
    if search:
        tasks = tasks.filter(
            Q(title__icontains=search)
            | Q(description__icontains=search)
            | Q(project__name__icontains=search)
            | Q(assigned_to__username__icontains=search)
        )
    if status:
        tasks = tasks.filter(status=status)
    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'search': search,
        'selected_status': status,
        'status_choices': Task.STATUS_CHOICES,
        'today': timezone.localdate(),
    })


@login_required
def task_form(request, pk=None):
    """Un seul formulaire pour ajouter ou modifier une tâche."""
    task = None
    title = 'Ajouter une tâche'
    if pk is not None:
        task = get_object_or_404(Task, pk=pk)
        title = 'Modifier la tâche'

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            task = form.save()

            if pk is None:
                action = 'Tâche créée'
            else:
                # Une boucle explicite remplace l'expression condensée d'origine.
                changed_names = []
                for field in form.changed_data:
                    changed_names.append(FIELD_NAMES[field])

                if changed_names:
                    action = 'Modification : ' + ', '.join(changed_names)
                else:
                    action = 'Formulaire enregistré sans modification'

            TaskHistory.objects.create(task=task, user=request.user, action=action)

            if pk is None:
                return redirect('task_list')
            return redirect('task_history', pk=task.pk)
    else:
        form = TaskForm(instance=task)

    return render(request, 'form.html', {
        'form': form,
        'title': title,
        'cancel_url': 'task_list',
    })


@login_required
def task_history(request, pk):
    task = get_object_or_404(Task.objects.select_related('project', 'assigned_to'), pk=pk)
    history = TaskHistory.objects.filter(task=task).select_related('user')
    return render(request, 'tasks/task_history.html', {'task': task, 'history': history})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'confirm_delete.html', {
        'object': task,
        'type': 'tâche',
        'cancel_url': 'task_list',
    })


def logout_view(request):
    logout(request)
    return redirect('login')

"""Les modèles décrivent les tables et leurs relations dans la base de données."""

from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models


class Division(models.Model):
    """Une division de la province : elle contient des services et des projets."""

    name = models.CharField('Nom', max_length=150, unique=True)
    description = models.TextField('Description', blank=True)

    def __str__(self):
        return self.name


class Service(models.Model):
    """Un service appartient à une seule division."""

    division = models.ForeignKey(
        Division, on_delete=models.CASCADE,
        related_name='services', verbose_name='Division',
    )
    name = models.CharField('Nom', max_length=150)
    description = models.TextField('Description', blank=True)

    class Meta:
        unique_together = ('division', 'name')

    def __str__(self):
        return f'{self.division} / {self.name}'


class User(AbstractUser):
    """Django fournit le compte et le mot de passe ; on ajoute l'organisation."""

    ROLE_CHOICES = [
        ('GOUVERNEUR', 'Gouverneur'),
        ('SG', 'Secrétaire Général'),
        ('CHEF_DIVISION', 'Chef de Division'),
        ('CHEF_SERVICE', 'Chef de Service'),
        ('FONCTIONNAIRE', 'Fonctionnaire'),
    ]

    role = models.CharField('Rôle', max_length=30, choices=ROLE_CHOICES, default='FONCTIONNAIRE')
    division = models.ForeignKey(
        Division, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='users', verbose_name='Division',
    )
    service = models.ForeignKey(
        Service, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='users', verbose_name='Service',
    )

    def __str__(self):
        return self.get_full_name() or self.username


class Project(models.Model):
    """Un projet appartient à une division et peut avoir un responsable."""

    STATUS_CHOICES = [
        ('PLANIFIE', 'Planifié'),
        ('ACTIF', 'Actif'),
        ('TERMINE', 'Terminé'),
        ('BLOQUE', 'Bloqué'),
    ]

    name = models.CharField('Nom du projet', max_length=200)
    description = models.TextField('Description', blank=True)
    division = models.ForeignKey(
        Division, on_delete=models.CASCADE,
        related_name='projects', verbose_name='Division',
    )
    manager = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='managed_projects', verbose_name='Responsable',
    )
    status = models.CharField('Statut', max_length=20, choices=STATUS_CHOICES, default='PLANIFIE')
    start_date = models.DateField('Date de début', null=True, blank=True)
    deadline = models.DateField('Date limite', null=True, blank=True)
    created_at = models.DateTimeField('Créé le', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Task(models.Model):
    """Une tâche appartient à un projet et peut être affectée à un utilisateur."""

    STATUS_CHOICES = [
        ('EN_ATTENTE', 'En attente'),
        ('EN_COURS', 'En cours'),
        ('TERMINEE', 'Terminée'),
        ('BLOQUEE', 'Bloquée'),
    ]
    PRIORITY_CHOICES = [
        ('FAIBLE', 'Faible'),
        ('MOYENNE', 'Moyenne'),
        ('HAUTE', 'Haute'),
        ('URGENTE', 'Urgente'),
    ]

    project = models.ForeignKey(
        Project, on_delete=models.CASCADE,
        related_name='tasks', verbose_name='Projet',
    )
    title = models.CharField('Titre', max_length=220)
    description = models.TextField('Description', blank=True)
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='assigned_tasks', verbose_name='Affectée à',
    )
    status = models.CharField('Statut', max_length=20, choices=STATUS_CHOICES, default='EN_ATTENTE')
    priority = models.CharField('Priorité', max_length=10, choices=PRIORITY_CHOICES, default='MOYENNE')
    deadline = models.DateField('Date limite', null=True, blank=True)
    created_at = models.DateTimeField('Créée le', auto_now_add=True)

    class Meta:
        ordering = ['deadline', '-created_at']

    def __str__(self):
        return self.title


class TaskHistory(models.Model):
    """Une ligne mémorise l'auteur, la date et l'action effectuée sur une tâche."""

    task = models.ForeignKey(
        Task, on_delete=models.CASCADE,
        related_name='history', verbose_name='Tâche',
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name='Utilisateur',
    )
    action = models.CharField('Action effectuée', max_length=255)
    date = models.DateTimeField('Date', auto_now_add=True)

    class Meta:
        ordering = ['-date']
        verbose_name = 'Historique de tâche'
        verbose_name_plural = 'Historiques des tâches'

    def __str__(self):
        return f'{self.task.title} - {self.action}'

from django.contrib import admin
from django.contrib.auth.views import LoginView
from django.urls import path

import management.views as views

# Chaque adresse appelle une vue ; « name » est utilisé dans les liens HTML.
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    # Django gère déjà la connexion : aucune classe personnalisée à créer.
    path('login/', LoginView.as_view(
        template_name='registration/login.html',
        redirect_authenticated_user=True,
    ), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('projets/', views.project_list, name='project_list'),
    path('projets/ajouter/', views.project_form, name='project_create'),
    path('projets/<int:pk>/modifier/', views.project_form, name='project_update'),
    path('projets/<int:pk>/supprimer/', views.project_delete, name='project_delete'),
    path('taches/', views.task_list, name='task_list'),
    path('taches/ajouter/', views.task_form, name='task_create'),
    path('taches/<int:pk>/modifier/', views.task_form, name='task_update'),
    path('taches/<int:pk>/historique/', views.task_history, name='task_history'),
    path('taches/<int:pk>/supprimer/', views.task_delete, name='task_delete'),
]

from django.contrib import admin
from django.urls import path
from First_project import views







urlpatterns = [

    path('admin/', admin.site.urls),
    path('', views.index,name='index.html'),
    path('home/', views.home, name='home.html'),
    path('current/', views.current,  name='current.html'),
    path('SDdescription/', views.SDdescription, name='SDdescription.html'),
    path('applyform', views.apply_form, name='applyform.html'),
    # path('success_apply/', success_, name='success_apply'),
    path('FDdescription/',views.FDdescription, name='FDdescription.html'),
    path('FSDdescription/', views.FSDdescription, name='FSDdescription.html'),
    path('Jdescription/', views.jdescription, name='jdescription.html'),
    path('rjdescription/', views.rjdescription, name='rjdescription.html'),
    path('pydescription/', views.pydescription, name='pydescription.html'),    
    path('galleryphoto/', views.galleryphoto,  name='galleryphoto.html'),
    path('event', views.event, name="event.html"),
    
    path('feedback/', views.feedback_form, name='feedback_form.html'),
    # path('success1/', success_views, name='success1.html'),

    # Job application form
    
    
    path('contact/', views.contact_views, name='contact_form.html'),
    path('application-data/', views.display_application_data, name='application_data'),
]
    

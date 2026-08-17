from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.certification_list,
        name="certification_list"
    ),

    path(
        "add/",
        views.add_certification,
        name="add_certification"
    ),

    path(
        "<int:id>/",
        views.certification_detail,
        name="certification_detail"
    ),

    path(
        "<int:id>/edit/",
        views.update_certification,
        name="update_certification"
    ),

    path(
        "<int:id>/delete/",
        views.delete_certification,
        name="delete_certification"
    ),

]
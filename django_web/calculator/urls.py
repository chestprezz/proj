from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("setup/<int:position>/", views.setup_detail, name="setup_detail"),
    path(
        "setup/<int:position>/<slug:variant_slug>/",
        views.setup_detail,
        name="setup_variant",
    ),
    path(
        "setup/<int:position>/<slug:variant_slug>/detail/",
        views.detail_error,
        name="detail_error",
    ),
]

from django.urls import path
from . import views

urlpatterns = [
    path("tickets/new/", views.TicketCreate.as_view(), name="ticket_create"),
    path("tickets/<int:pk>/edit/", views.TicketUpdate.as_view(), name="ticket_edit"),
    path("", views.TicketList.as_view(), name="ticket_list"),
    path("tickets/<int:pk>/", views.TicketDetail.as_view(), name="ticket_detail"),
]

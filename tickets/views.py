from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import CreateView, UpdateView
from .forms import TicketForm
from django.views.generic import DetailView, ListView
from .models import Ticket


class TicketList(LoginRequiredMixin, ListView):
    queryset = Ticket.objects.select_related("category", "reporter")
    ordering = ["-created_at", "-pk"]
    template_name = "ticket_list.html"


class TicketDetail(LoginRequiredMixin, DetailView):
    model = Ticket
    template_name = "ticket_detail.html"


class TicketCreate(LoginRequiredMixin, CreateView):
    model = Ticket
    form_class = TicketForm
    template_name = "ticket_form.html"

    def form_valid(self, form):
        form.instance.reporter = self.request.user
        return super().form_valid(form)


class TicketUpdate(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Ticket
    form_class = TicketForm
    template_name = "ticket_form.html"

    def test_func(self):
        return self.get_object().reporter_id == self.request.user.pk

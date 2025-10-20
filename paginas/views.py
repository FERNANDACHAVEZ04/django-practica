from django.views.generic import TemplateView

class PaginaInicioView(TemplateView):
    template_name = 'inicio.html'

class PaginaAcercaView(TemplateView):
    template_name = 'acerca.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['Nombre'] = 'Proyecto Corp'
        context["apellido"] = [
            'Desarrollo de Plataformas Web',
            'Bases de Datos',
            'Sistemas Operativos'
        ]
        return context
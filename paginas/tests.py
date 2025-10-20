from django.test import SimpleTestCase
from django.urls import reverse

class PaginaInicioTest(SimpleTestCase):
    def test_url_status_code(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

        def test_url_by_name(self):
            response = self.client.get(reverse('inicio'))
            self.assertEqual(response.status_code, 200)

            def test_template_content(self):
                response = self.client.get(reverse('inicio'))
                self.assertContains(response, "inicio.html")
                self.assertContains(response, "Bienvenido a Mi Sitio Web")
                self.assertContains(response, '<a href="/">Inicio</a>')


                class PaginaAcercaTest(SimpleTestCase):
                    def test_url_by_name(self):
                        response = self.client.get(reverse('acerca'))
                        self.assertEqual(response.status_code, 200)


                        def test_template_contect_and_context(self):
                            response = self.client.get(reverse('acerca'))
                            self.assertTemplateUsed(response, "acerca.html")

                            self.assertContains(response, "Proyecto Corp")
                            self.assertContains(response, "Desarrollo de Plataformas Web")
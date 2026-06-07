from django.views import View

from django.shortcuts import render


class ChangeEmailSentView(View):
    template_name = 'emails/change_email_sent.html'

    def get(self, request):

        new_email = request.session.get('new_email', None)

        return render(request, self.template_name, context={'new_email': new_email})

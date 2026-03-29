from django.contrib.auth.views import LoginView
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from openscada.authentication import generate_token


class JWTAuthLoginView(LoginView):
    def form_valid(self, form):
        """Security check complete. Log the user in."""
        from django.contrib.auth import login
        user = form.get_user()
        login(self.request, user)
        
        # Generate JWT token and set in cookie
        token = generate_token(user)
        response = HttpResponseRedirect(self.get_success_url())
        response.set_cookie(
            'jwt_token', 
            token, 
            max_age=60*60*24*7,  # 7 days
            httponly=True,
            samesite='Lax'
        )
        return response

    def form_invalid(self, form):
        return super().form_invalid(form)

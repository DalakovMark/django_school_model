from django.contrib.auth.mixins import UserPassesTestMixin
from main_app.utils import is_user_super_user


class UserIsAdminMixin(UserPassesTestMixin):

    def test_func(self):
        return is_user_super_user(self.request.user)
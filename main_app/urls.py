

from django.urls import path
from main_app.views import func_views, generic_views
from django.urls import path, include
from main_app.views.homework_querysets import homework_querysets

urlpatterns = [
    # path('employees/', func_views.employee_list, name='employee_list'),
    path('employees/', generic_views.EmployeeListView.as_view(), name='employee_list'),
    path('employees/update/<int:pk>', generic_views.EmployeeUpdateView.as_view, name='employee_update'),
    path('employees/delete/<int:pk>', func_views.employee_delete, name='employee_delete'),
    path("homework_querysets/", homework_querysets, name="homework_querysets"),

]
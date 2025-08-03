from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello from main_app!")





def hello():
    return "hello"

# # Pattern Singleton
# class DbConnection:
#     obj = None
#     def __new__(cls, *args, **kwargs):
#         if cls.obj is not None:
#             return  cls.obj
#         else:
#             super().__new__()
#
#     def __init__(self):
#         DbConnection.obj = self
#         connect_to_db()
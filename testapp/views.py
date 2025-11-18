from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
import json
# Create your views here.
def http_view(request):
    emp_data={
            "emp_id":"QUAL010",
            "name":"Shiva_Kumar",
            "role":"associate_engineer",
        }

    response=f'''<h1>
    employee number:{emp_data["emp_id"]}<br>
    employee name:{emp_data["name"]}<br>
    employee role:{emp_data["role"]}<br>
    </h1>'''
    return HttpResponse(response)

def http_to_json_view(request):
    emp_data={
            "emp_id":"QUAL010",
            "name":"Nalla_Abhijith",
            "role":"associate_engineer",
        }
    response=json.dumps(emp_data) #--> [dumps]: Which converts python Dictionary to Json Data
    return HttpResponse(response)

def json_view(request):
    emp_data={
            "emp_id":"QUAL020",
            "name":"Vayu_Kumar",
            "role":"associate_engineer",
        }
    return JsonResponse(emp_data)


from django.views.generic import View

class JsonCBV(View):
    def get(self,request,*args,**kwargs):
        emp_data={
            "emp_id":"QUAL030",
            "name":"Shiva_Kumar",
            "role":"Python Full Stack",
        }

        return JsonResponse(emp_data)

from testapp.mixins import HttpResponseMixin

class JsonCBV2(View, HttpResponseMixin):
    def get(self, request, *args, **kwargs):
        emp_http_dict1 = {"msg1": "This is from GET method"}
        json_data = json.dumps(emp_http_dict1)
        return self.render_to_response(json_data)

    def post(self, request, *args, **kwargs):
        print("POST received")
        emp_http_dict2 = {"msg2": "This is from POST method"}
        json_data = json.dumps(emp_http_dict2)
        return self.render_to_response(json_data)

    def put(self, request, *args, **kwargs):
        emp_http_dict3 = {"msg3": "This is from PUT method"}
        json_data = json.dumps(emp_http_dict3)
        return self.render_to_response(json_data)

    def delete(self, request, *args, **kwargs):
        emp_http_dict4 = {"msg4": "This is from DELETE method"}
        json_data = json.dumps(emp_http_dict4)
        return self.render_to_response(json_data)

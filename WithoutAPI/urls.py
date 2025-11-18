
from django.contrib import admin
from django.urls import path
from testapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path("http-api/",views.http_view),
    path("http-json-api/",views.http_to_json_view),
    path("json-api/",views.json_view),
    path('cbv-json-api/',views.JsonCBV.as_view()),
    path('cbv-json-api2/',views.JsonCBV2.as_view(),name="cbv-json-api2")
]

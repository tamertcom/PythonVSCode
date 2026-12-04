from http.client import HTTPResponse

from django.shortcuts import render
from django.http import HttpResponse, Http404, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse

course_dictionary = {
    "python": "Python Course Page",
    "java": "Java Course Page",
    "kotlin": "Kotlin Course Page",
    "swift": "Swift Course Page"
    }

def index(request):
    return HttpResponse("This is first Django Project, First Index")

def course(request, item):
    try:
        course = course_dictionary[item]
        return HttpResponse(course_dictionary[item])
    except:
        #raise Http404("Course not found! Please look for another course!")
        return HttpResponseNotFound ("Course not found! Please look for another course!")
    #return HttpResponse(course_dictionary.get(item, "Course not found"))

def multiply_view(request, num1, num2):
    return HTTPResponse(f"{num1} * {num2} = {num1 * num2}")

def course_number_view(request, num1):
    course_list = list(course_dictionary.keys())
    try:
        course = course_list[num1]
        page_to_go = reverse("course", args=[course])
        return HttpResponseRedirect(page_to_go)
    except:
        return HttpResponseNotFound("Course not found! Please look for another course!")
    
    
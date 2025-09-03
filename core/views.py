from django.shortcuts import render, HttpResponse

# Create your views here.

def hello(request, nome, sobrenome, idade):
    return HttpResponse('<h1>Olá {} {} de {} anos</h1>'.format(nome, sobrenome, idade))
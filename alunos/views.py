from django.shortcuts import render

# Create your views here.
def lista(request):
    return render(request, 'alunos/lista.html')

def novo(request):
    return render(request, 'alunos/novo.html')

def detalhe(request):
    return render(request, 'alunos/detalhe.html')
from django.http import HttpResponse
from django.shortcuts import render, redirect


# Create your views here.
# def Home(request):
#     return HttpResponse('home page')
#
# def Addbook(request):
#     return HttpResponse('add book page')
#
# def viewbook(reques):
#     return HttpResponse('view book')

# def Home(request):
#     context={'name':'arun','age':25}
#     return render(request,'home.html',context).
from django.views import View
class Home(View):
    def get(self,request):
        return render(request, 'home.html',)
from book.forms import AddbookForm
from book.models import Book
# def Addbook(request):
#     if(request.method=='GET'):
#         form_instance=AddbookForm()
#         context={'form':form_instance}
#         return render(request,'addbook.html',context)
#     if (request.method == 'POST'):
#         print(request.POST)
#         print(request.FILES)
#         form_instance = AddbookForm(request.POST,request.FILES)
#         if (form_instance.is_valid()):
#             # data = form_instance.cleaned_data
#             # b=Book.objects.create(**data)
#             # b.save()
#             form_instance.save()
#         return redirect('book:viewbook')
class Addbooks(View):
    def get(self,request):
        form_instance = AddbookForm()
        context={'form':form_instance}
        return render(request,'addbook.html',context)
    def post(self,request):
        form_instance = AddbookForm(request.POST, request.FILES)
        if (form_instance.is_valid()):
                    # data = form_instance.cleaned_data
                    # b=Book.objects.create(**data)
                    # b.save()
                form_instance.save()
                return redirect('book:viewbook')
# def viewbook(request):
#     b=Book.objects.all()
#     print(b)
#     context={'books':b}
#     return render(request,'view.html',context)
class Viewbooks(View):
    def get(self,request):
        b = Book.objects.all()
        print(b)
        context={'books':b}
        return render(request,'view.html',context)
# def detail(request,i):
#     b=Book.objects.get(id=i)
#     context={'book':b}
#     return render(request,'detail.html',context)
class Detail(View):
    def get(self,request,i):
     b=Book.objects.get(id=i)
     context={'book':b}
     return render(request,'detail.html',context)
# def delete(request,i):
#     b=Book.objects.get(id=i)
#     b.delete()
#     return redirect('book:viewbook')
class Delete(View):
    def get(self,request,i):
        b = Book.objects.get(id=i)
        b.delete()
        return redirect('book:viewbook')
# def edit(request,i):
#     if(request.method=='GET'):
#         b=Book.objects.get(id=1)
#         form_instance=AddbookForm(instance=b)
#         context={'form':form_instance}
#         return render(request,'edit.html',context)
#     if(request.method=='POST'):
#         b=Book.objects.get(id=i)
#         form_instance=AddbookForm(request.POST,request.FILES,instance=b)
#         if form_instance.is_valid():
#             form_instance.save()
#             return redirect('book:viewbook')

class Edit(View):
    def get(self,request,i):
        b=Book.objects.get(id=i)
        form_instance=AddbookForm(instance=b)
        context={'form':form_instance}
        return render(request,'edit.html',context)
    def post(self,request,i):
        b=Book.objects.get(id=i)
        form_instance=AddbookForm(request.POST,request.FILES,instance=b)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('book:viewbook')

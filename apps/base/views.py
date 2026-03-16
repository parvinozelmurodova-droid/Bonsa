from django.shortcuts import render

def home(request):
    return render(request,'pages/home.html')


def about(request):
    return render(request,'pages/about.html')



def members(request):
    return render(request,'pages/members.html')


def portfolio(request):
    return render(request,'pages/portfolio.html')

def pricing(request):
    return render(request,'pages/pricing.html')


def error_404(request):
    return render(request,'pages/404.html')


def faq(request):
    return render(request,'pages/faq.html')


def signin(request):
    return render(request,'pages/sign-in.html')


def signup(request):
    return render(request,'pages/sign-up.html')


def recoverpassword(request):
    return render(request,'pages/recover-password.html')


def termscondition(request):
    return render(request,'pages/terms-condition.html')


def privacypolicy(request):
    return render(request,'pages/privacy-policy.html')


def services(request):
    return render(request,'pages/services.html')


def testimonial(request):
    return render(request,'pages/testimonial.html')


def blog(request):
    return render(request,'pages/blog.html')


def contact(request):
    return render(request,'pages/contact.html')
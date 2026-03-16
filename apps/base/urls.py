from django.urls import path
from .views import home,about,members,portfolio,pricing,error_404,faq,signin,signup,recoverpassword,termscondition,privacypolicy,services,testimonial,blog,contact

urlpatterns = [
    path('',home, name='home'),
    path('about/',about, name='about'),
    path('members/',members,name='members'),
    path('portfolio/',portfolio,name='portfolio'),
    path('pricing/',pricing,name='pricing'),
    path('404/',error_404,name='404'),
    path('faq/',faq,name='faq'),
    path('sign-in/',signin,name='sign-in'),
    path('sign-up/',signup,name='sign-up'),
    path('recover-password/',recoverpassword,name='recover-password'),
    path('terms-condition/',termscondition,name='terms-condition'),
    path('privacy-policy',privacypolicy,name='privacy-policy'),
    path('services',services,name='services'),
    path('testimonial',testimonial,name='testimonial'),
    path('blog',blog,name='blog'),
    path('contact',contact,name='contact')



]




from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import get_object_or_404

# Create your views here.

# def home(request):
#    context = {
#      'name': 'Emmy Dolls',
#      'post':[
#         {'title':' i am late to the party'},
#         {'title':'Today is a good day'},
#         {'title':'i love Django'},
#      ]
#    }
   # return render(request,'blog/index.html', context)

#create your views here
from .models import Post

def home (request):
   posts = Post.objects.all()
   return render(request, 'blog/index.html', {'posts':posts})

def post_detail_view (request, pk):
   post = get_object_or_404(Post, pk=pk)
   return render(request, 'blog/detail.html', {'post':post})
   
from django.shortcuts import render
from .models import Post

# Create your views here.
def posts_list(request):
    posts = Post.objects.all().order_by('-date')
    return render(request, 'posts/posts_list.html', {'posts': posts})

def home(request):
    return render(request, 'home.html')

def GCSE(request):
    return render(request, 'GCSE.html')

def A_level(request):
    return render(request, 'Alevel.html')

def AI_Quiz_Generation(request):
    return render(request, 'AI_Quiz_Generation.html')

def login(request):
    return render(request, 'Log_in.html')

def molecular_simulation(request):
    return render(request, 'Molecular_simulation.html')

def aqa_a_level(request):
    return render(request, 'AQA_ALevel.html')

def edexcel_a_level(request):
    return render(request, 'Edexcel_ALevel.html')

def ocr_alevel_selection(request):
    return render(request, 'OCR_ALevel_selection.html')

def eduqas_a_level(request):
    return render(request, 'Eduqas_ALevel.html')

def ocr_a_a_level(request):
    return render(request, 'OCR_A_ALevel.html')

def ocr_b_a_level(request):
    return render(request, 'OCR_B_ALevel.html')

def eduqas_a_level(request):
    return render(request, 'Eduqas_ALevel.html')

def aqa_gcse_selection(request):
    return render(request, 'AQA_GCSE_Selection.html')

def edexcel_gcse_selection(request):
    return render(request, 'Edexcel_GCSE_Selection.html')

def ocr_gcse_selection(request):
    return render(request, 'OCR_GCSE_Selection.html')

def eduqas_gcse_selection(request):
    return render(request, 'Eduqas_GCSE_Selection.html')

def aqa_gcse_combined_science(request):
    return render(request, 'AQA_GCSE_Combined_Science_Page.html')

def aqa_gcse_triple_science(request):
    return render(request, 'AQA_GCSE_Triple_Science_Page.html')

def edexcel_gcse_combined_science(request):
    return render(request, 'Edexcel_GCSE_Combined_Science_Page.html')

def edexcel_gcse_triple_science(request):
    return render(request, 'Edexcel_GCSE_Triple_Science_Page.html')

def ocr_gcse_combined_science(request):
    return render(request, 'OCR_GCSE_Combined_Science_Page.html')

def ocr_gcse_triple_science(request):
    return render(request, 'OCR_GCSE_Triple_Science.html')

def eduqas_gcse_combined_science(request):
    return render(request, 'Eduqas_GCSE_Combined_Science_Page.html')

def eduqas_gcse_triple_science(request):
    return render(request, 'Eduqas_GCSE_Triple_Science_Page.html')

def password_reset(request):
    return render(request, 'password_reset.html')
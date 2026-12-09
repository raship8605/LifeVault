
# Create your views here.

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Document, Category


@login_required
def upload_document(request):

    if request.method == 'POST':

        title = request.POST.get('title')
        category_id = request.POST.get('category')
        uploaded_file = request.FILES.get('file')

        # Check required fields
        if not title or not category_id or not uploaded_file:
            messages.error(request, "Please fill in all fields.")
            return redirect('upload_document')

        # Validate file extension
        allowed_extensions = ['.pdf', '.jpg', '.jpeg', '.png']

        import os
        extension = os.path.splitext(uploaded_file.name)[1].lower()

        if extension not in allowed_extensions:
            messages.error(request, "Only PDF, JPG, JPEG and PNG files are allowed.")
            return redirect('upload_document')

        # Validate file size (5 MB)
        if uploaded_file.size > 5 * 1024 * 1024:
            messages.error(request, "File size must not exceed 5 MB.")
            return redirect('upload_document')

        # Get category
        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            messages.error(request, "Invalid category selected.")
            return redirect('upload_document')

        # Save document
        Document.objects.create(
            user=request.user,
            category=category,
            title=title,
            file=uploaded_file
        )

        messages.success(request, "Document uploaded successfully!")
        return redirect('upload_document')

    categories = Category.objects.all()

    return render(request, 'documents/upload.html', {
        'categories': categories
    })

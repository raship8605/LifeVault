
import os

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import FileResponse
from django.core.exceptions import ValidationError
from ai_engine.text_extractor import extract_document_information
from .models import Document, Category, ExtractedData


# ==========================================
# 1. UPLOAD DOCUMENT
# ==========================================




@login_required
def upload_document(request):

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        category_id = request.POST.get('category')
        uploaded_file = request.FILES.get('file')

        # Check required fields
        if not title or not category_id or not uploaded_file:
            messages.error(request, "Please fill in all fields.")
            return redirect('upload_document')

        # Validate file extension
        allowed_extensions = ['.pdf', '.jpg', '.jpeg', '.png']

        extension = os.path.splitext(uploaded_file.name)[1].lower()

        if extension not in allowed_extensions:
            messages.error(
                request,
                "Only PDF, JPG, JPEG and PNG files are allowed."
            )
            return redirect('upload_document')

        # Validate file size (5 MB)
        max_size = 5 * 1024 * 1024

        if uploaded_file.size > max_size:
            messages.error(
                request,
                "File size must not exceed 5 MB."
            )
            return redirect('upload_document')

        # Get selected category
        category = get_object_or_404(Category, id=category_id)

        # Save document
        document = Document.objects.create(
            user=request.user,
            category=category,
            title=title,
            file=uploaded_file
        )

        # Extract and save information from PDF
        if extension == '.pdf':

            print("PDF extraction started...")

            information = extract_document_information(
                document.file.path
            )

            print("PDF extraction completed.")

            extracted_data, created = ExtractedData.objects.update_or_create(
                document=document,
                defaults={
                    'email': information.get('email') or '',
                    'phone': information.get('phone') or '',
                    'extracted_dates': information.get('dates', [])
                }
            )

            print("Database record created:", created)
            print("ExtractedData ID:", extracted_data.id)
            print("Document ID:", document.id)

        # Display success message
        messages.success(
            request,
            "Document uploaded successfully!"
        )

        return redirect('document_list')

    # Display categories
    categories = Category.objects.all()

    return render(
        request,
        'documents/upload.html',
        {'categories': categories}
    )



# ==========================================
# 2. DISPLAY ALL USER DOCUMENTS
# ==========================================

@login_required
def document_list(request):

    documents = Document.objects.filter(
        user=request.user
    ).select_related('category').order_by('-upload_date')

    return render(
        request,
        'documents/document_list.html',
        {'documents': documents}
    )


# ==========================================
# 3. VIEW DOCUMENT DETAILS
# ==========================================

@login_required
def document_detail(request, id):

    document = get_object_or_404(
        Document,
        id=id,
        user=request.user
    )

    return render(
        request,
        'documents/document_detail.html',
        {'document': document}
    )


# ==========================================
# 4. DOWNLOAD DOCUMENT
# ==========================================

@login_required
def download_document(request, id):

    document = get_object_or_404(
        Document,
        id=id,
        user=request.user
    )

    return FileResponse(
        document.file.open('rb'),
        as_attachment=True,
        filename=os.path.basename(document.file.name)
    )


# ==========================================
# 5. DELETE DOCUMENT
# ==========================================

@login_required
def delete_document(request, id):

    if request.method != 'POST':
        return redirect('document_list')

    document = get_object_or_404(
        Document,
        id=id,
        user=request.user
    )

    document.delete()

    messages.success(
        request,
        "Document deleted successfully!"
    )

    return redirect('document_list')

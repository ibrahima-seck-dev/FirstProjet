from django.shortcuts import render , redirect
from django.http import HttpResponse
from listings.models import Band
from listings.models import Listing
from  listings.forms import ContactUsForm , BandForm ,ListingForm
from django.core.mail import send_mail



def band_list(request):
    bands = Band.objects.all()
    return render(request,'listings/band_list.html',
    {'bands': bands})

def band_detail(request,id):
    band=Band.objects.get(id=id)
    return render(request,'listings/band_detail.html',{"id":band})

def about(request):
   return render(request,'listings/about.html')

def listings(request):
    listings=Listing.objects.all()
    return render(request,'listings/listings.html',
    {'listings':listings})

def listing_detail(request,id):
    listing=Listing.objects.get(id=id)
    return render(request , 'listings/listing_details.html',{"id":listing})
  
def email_sent(request):
    return render(request , 'listings/email_sent.html')

def contact(request):
    if request.method == 'POST':
        form = ContactUsForm(request.POST)
        if form.is_valid():
            send_mail(
                subject=f"Message from {form.cleaned_data['name'] or 'acronyme'} via MerchEx Contact Us form",
                message=form.cleaned_data['message'],
                from_email=form.cleaned_data['email'],
                recipient_list=['admin@example.com']  # Remplace par ton adresse mail
            )
            return redirect('email-sent')
    else:
        form = ContactUsForm()

    return render(request, 'listings/contact.html', {'form': form})
def band_create(request):
  if request.method=='POST':
     form=BandForm(request.POST)
     if form.is_valid():
         band=form.save()
         return redirect('band-detail', id=band.id)
  else:
      form=BandForm()

  return render(request,'listings/band_create.html',{"form":form})

def listing_create(request):
    if request.method=='POST':
        form=ListingForm(request.POST)
        if form.is_valid():
            listing=form.save()
            return redirect('listing-detail', id=listing.id)
    else:
        form = ListingForm()    
    return render(request, 'listings/listing_create.html',{"form":form})

def band_update(request , id):
    band=Band.objects.get(id=id)
    form=BandForm(request.POST,instance=band)
    if form.is_valid():
        form.save()
        return redirect ('band-detail',id=band.id)    
    else:
        form = BandForm(instance=band)
        return render(request,'listings/band_update.html',{"form":form})
    
    
def listing_update(request, id):
    if request=='POST':
        listing=Listing.objects.get(id=id)
        form=ListingForm(request.POST,instance=listing)     
        if form.is_valid():
            form.save()
            return redirect('listing-detail',id=listing.id)
    else:
        form =ListingForm(instance=listing)    
        return render(request,'listings/listing_update.html',{"form":form})
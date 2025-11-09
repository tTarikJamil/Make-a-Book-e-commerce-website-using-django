from django.shortcuts import render, get_object_or_404, redirect
from .cart import Cart
from store.models import Book, Order, Customer
from django.http import JsonResponse, HttpResponseBadRequest
from .forms import CheckoutForm
def cart_summary(request):
    cart = Cart(request)
    cart_books = cart.get_prods()       
    quantities = cart.get_quants()      
    totals = cart.cart_total()         
    shipping = 20                        
    total = totals + shipping            
    subtotals = cart.cart_subtotals()  

    code = request.GET.get("code", "").strip().lower()
    discount_percent = 0

    if code == "coupon":          # coupon code
        discount_percent = 5
    elif code == "gift":   # gift card
        discount_percent = 10

    discount_amount = total * discount_percent / 100
    total_after_discount = total - discount_amount

    return render(
        request,
        "cart_summary.html",
        {
            "cart_books": cart_books,
            "quantities": quantities,
            "totals": totals,                  
            "subtotals": subtotals,            
            "shipping": shipping,              
            "discount_percent": discount_percent,
            "discount_amount": discount_amount,
            "total": total_after_discount,    
        },
    )


def cart_add(request):
	cart = Cart(request)
	if request.POST.get('action') == 'post':
		book_id = int(request.POST.get('book_id'))
		book_qty = int(request.POST.get('book_qty'))
		book = get_object_or_404(Book, id=book_id)
		cart.add(book=book,quantity = book_qty)
		cart_quantity = cart.__len__()
		response = JsonResponse({'qty': cart_quantity})
		return response
	
def cart_update(request):
	cart = Cart(request)
	if request.POST.get('action') == 'post':
		book_id = int(request.POST.get('book_id'))
		book_qty = int(request.POST.get('book_qty'))

		cart.update(book = book_id, quantity = book_qty)
		response = JsonResponse({'qty':book_qty})
		return response

def cart_delete(request):
	if request.method == 'POST' and request.POST.get('action') == 'post':
		cart = Cart(request)
		book_id = request.POST.get('product_id')  # match your AJAX key
		if book_id:
			cart.delete(book=book_id)
			return JsonResponse({'deleted': book_id})
		else:
			return HttpResponseBadRequest("Missing book_id")
	else:
		# if someone visits via GET
		return JsonResponse({'error': 'Invalid request'}, status=400)






def checkout(request):
    cart = Cart(request)
    cart_books = cart.get_prods()
    total = cart.cart_total() + 20  # shipping fee

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Create or get the customer
            customer, created = Customer.objects.get_or_create(
                email=form.cleaned_data['email'],
                defaults={
                    'first_name': form.cleaned_data['full_name'].split()[0],
                    'last_name': ' '.join(form.cleaned_data['full_name'].split()[1:]),
                    'phone': form.cleaned_data['phone'],
                    'password': '',
                }
            )

            # Create one Order object for the entire order
            order = Order.objects.create(
                customer=customer,
                address=form.cleaned_data['address'],
                phone=form.cleaned_data['phone'],
                total_price=total
            )

            # Optionally store which books were ordered
            for book in cart_books:
                quantity = cart.cart[str(book.id)]
                order.products.add(book)

            # Clear the cart
            cart.clear() 

            # Redirect to confirmation page, sending order id
            return redirect('order_confirm', order_id=order.id)
    else:
        form = CheckoutForm()

    context = {
        'form': form,
        'cart_items': [
            {'book': b, 'quantity': cart.cart[str(b.id)], 'total_price': b.price * cart.cart[str(b.id)]}
            for b in cart_books
        ],
        'total': total,
    }
    return render(request, 'checkout.html', context)


def order_confirm(request, order_id):
    order = Order.objects.get(id=order_id)
    context = {'order': order}
    return render(request, 'order_confirm.html', context)
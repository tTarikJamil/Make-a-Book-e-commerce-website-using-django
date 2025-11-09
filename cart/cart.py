from store.models import Book
class Cart():
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart

 
    def clear(self):
        self.session['cart'] = {}
        self.session.modified = True
       
    def add(self,book,quantity):
        book_id = str(book.id)
        book_qty = str(quantity)
        if book_id in self.cart:
            pass
        else:
            # self.cart[book_id] = {'price': str(book.price)}
            self.cart[book_id] = int(book_qty)
        self.session.modified = True
    
    def cart_total(self):
        book_ids = self.cart.keys()
        books = Book.objects.filter(id__in = book_ids)
        quantities = self.cart
        total = 0
        for key,value in quantities.items():
            key = int(key)
            for book in books:
                if book.id == key:
                    if book.is_sale:
                        total = total + (book.sale_price * value)
                    else:
                        total = total + (book.price * value)
        return total
    
    def cart_subtotals(self):
        book_ids = self.cart.keys()
        books = Book.objects.filter(id__in=book_ids)
        quantities = self.cart
        subtotals = {}

        for key, value in quantities.items():
            key = int(key)
            for book in books:
                if book.id == key:
                    if book.is_sale:
                        subtotal = book.sale_price * value
                    else:
                        subtotal = book.price * value
                    subtotals[book.id] = subtotal
        return subtotals




    def __len__(self):
        return len(self.cart)
    
    def get_prods(self):
        book_ids = list(self.cart.keys())[::-1]
        books = Book.objects.filter(id__in = book_ids)
        return books
    
    def get_quants(self):
        quantities = self.cart
        return quantities
    
    def update(self,book,quantity):
        book_id = str(book)
        book_qty = int(quantity)
        ourcart = self.cart
        ourcart[book_id] = book_qty

        self.session.modified = True
        thing = self.cart
        return thing
    
    def delete(self, book):
        book_id = str(book)
        # Delete from dictionary/cart
        if book_id in self.cart:
            del self.cart[book_id]
        self.session.modified = True
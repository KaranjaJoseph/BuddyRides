def cart_item_count(request):
    """
    Returns the total number of items in the cart stored in session.
    This makes 'cart_item_count' available in all templates.
    """
    cart = request.session.get('cart', {})
    count = sum(item['quantity'] for item in cart.values())
    return {'cart_item_count': count}

from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework import status
from .models import Product, Video, CartItem
from .forms import ProductForm
from .serializers import ProductSerializer, CartItemSerializer
from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .serializers import ProductSerializer
from .forms import ProductForm
from django.contrib.auth.decorators import login_required


@login_required
def product_list_view(request):
    products = Product.objects.all().select_related('category')
    grouped_products = {}
    for p in products:
        category_name = p.category.name if p.category else "Без категории"
        grouped_products.setdefault(category_name, []).append(p)
    return render(request, 'product/product_list.html', {'grouped_products': grouped_products})

@login_required
def product_detail_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product/product_detail.html', {'product': product})

@login_required
def add_product_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.host_user = request.user
            product.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'product/add_product.html', {'form': form})

@api_view(['GET'])
def api_product_list(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def api_product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    serializer = ProductSerializer(product)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def api_add_product(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(host_user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def api_update_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, host_user=request.user)
    serializer = ProductSerializer(product, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def api_delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, host_user=request.user)
    product.delete()
    return Response({'message': 'Product deleted successfully'}, status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
def api_top_products(request):
    top_products = Product.objects.all().order_by('-popularity')[:5]
    serializer = ProductSerializer(top_products, many=True)
    return Response(serializer.data)




# Cart Views
@login_required
def cart_view(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total = sum([item.total_price for item in cart_items])
    recommendations = Product.objects.exclude(
        id__in=cart_items.values_list('product_id', flat=True)
    ).order_by('-popularity')[:5]  

    return render(request, 'cart/cart.html', {
        'cart_items': cart_items,
        'total': total,
        'recommendations': recommendations,
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def cart_api_list(request):
    cart_items = CartItem.objects.filter(user=request.user)
    serializer = CartItemSerializer(cart_items, many=True)
    total = sum([item.total_price for item in cart_items])
    return Response({'cart_items': serializer.data, 'total': total})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_to_cart_api(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return Response({'product': product.name, 'quantity': cart_item.quantity})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def remove_from_cart_api(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item = CartItem.objects.filter(user=request.user, product=product).first()
    if cart_item:
        cart_item.quantity -= 1
        if cart_item.quantity <= 0:
            cart_item.delete()
            quantity = 0
        else:
            cart_item.save()
            quantity = cart_item.quantity
        return Response({'product': product.name, 'quantity': quantity})
    return Response({'product': product.name, 'quantity': 0}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_cart_item_api(request, product_id):
    cart_item = CartItem.objects.filter(user=request.user, product_id=product_id).first()
    if cart_item:
        cart_item.delete()
        return Response({'message': 'Удалено'})
    return Response({'error': 'Не найдено'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def recommendations_api(request):
    cart_items_ids = CartItem.objects.filter(user=request.user).values_list('product_id', flat=True)
    recommendations = Product.objects.exclude(id__in=cart_items_ids).order_by('-popularity')[:5]
    data = [{'id': p.id, 'name': p.name, 'price': p.price} for p in recommendations]
    return Response({'recommendations': data})



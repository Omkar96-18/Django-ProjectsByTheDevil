from django.urls import path
from .views import Index, store, Signup, Login, logout, Cart, Checkout, OrderView
from .auth import auth_middleware
from django.conf.urls.static import static
from main import settings

urlpatterns = [
    path('', Index.as_view(), name='homepage'),
    path('store', store, name='store'),
    path('signup', Signup.as_view(), name='signup'),
    path('login',Login.as_view(), name='login'),
    path('logout', logout, name='logout'),
    path('cart', auth_middleware(Cart.as_view()), name='cart'),
    path('checkout', Checkout.as_view(), name='checkout'),
    path('orders', auth_middleware(OrderView.as_view()), name='orders'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

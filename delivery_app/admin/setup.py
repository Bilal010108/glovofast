from .views import UserProfileAdmin, CategoryAdmin, StoreAdmin, CantactAdmin, ProductAdmin, ComboProductAdmin, \
    CourierAdmin, OrderAdmin

from delivery_app.db.database import engine
from sqladmin import Admin,ModelView
from delivery_app.db.models import UserProfile, Category, Store, Cantact,Product,ComboProduct,Courier,Order



def setup(delivery_app):
    admin = Admin(delivery_app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(CategoryAdmin)
    admin.add_view(StoreAdmin)
    admin.add_view(CantactAdmin)
    admin.add_view(ProductAdmin)
    admin.add_view(ComboProductAdmin)
    admin.add_view(CourierAdmin)
    admin.add_view(OrderAdmin)




















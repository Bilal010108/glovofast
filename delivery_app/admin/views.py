from delivery_app.db.models import UserProfile, Cantact, Category, Store, ComboProduct, Courier,Order,Courier, Product

from sqladmin import ModelView



class UserProfileAdmin(ModelView,model=UserProfile):
    colum_list =[UserProfile.id,UserProfile.username]
    name = 'User'
    name_plural = 'Users'

class CategoryAdmin(ModelView,model=Category):
    colum_list =[Category.id,Category.category_name,]
    name = 'Category'
    name_plural = 'Categories'


class StoreAdmin(ModelView,model=Store):
    colum_list =[Store.id,Store.store_name]

class CantactAdmin(ModelView,model=Cantact):
    colum_list =[Cantact.id,Cantact.cantact_number]

class ProductAdmin(ModelView,model=Product):
    colum_list =[Product.id,Product.product_name]


class ComboProductAdmin(ModelView,model=ComboProduct):
    colum_list =[ComboProduct.id,ComboProduct.product_name]


class CourierAdmin(ModelView,model=Courier):
    colum_list =[Courier.id]

class OrderAdmin(ModelView,model=Order):
    colum_list =[Order.id]

from mysite.database.models import UserProfile, Category, SubCategory, Product, ProductImage, Review
from sqladmin import ModelView


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name, UserProfile.username]


class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.category_name, Category.category_image]


class SubCategoryAdmin(ModelView, model=SubCategory):
    column_list = [SubCategory.subcategory_name]


class ProductAdmin(ModelView, model=Product):
    column_list = [Product.product_name, Product.price, Product.description]


class ProductImageAdmin(ModelView, model=ProductImage):
    column_list = [ProductImage.image]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id, Review.text, Review.stars]


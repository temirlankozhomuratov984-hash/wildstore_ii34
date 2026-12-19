from modeltranslation.translator import TranslationOptions, register
from .models import Category,Product,SubCategory


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields =('Category_name',)

@register(SubCategory)
class SubCategoryTranslationOptions(TranslationOptions):
    fields =('SubCategory_name',)

@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields =('Product_name', 'description')

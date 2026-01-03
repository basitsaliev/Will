from fastapi import FastAPI
from sqlalchemy.sql.functions import user
from mysite.api import users, category, subcategory, product, productimage, review, auth
from mysite.admin.setup import setup_admin
import uvicorn

fast_app = FastAPI()
fast_app.include_router(users.user_router)
fast_app.include_router(category.category_router)
fast_app.include_router(subcategory.subcategory_router)
fast_app.include_router(product.product_router)
fast_app.include_router(productimage.productimage_router)
fast_app.include_router(review.review_router)
fast_app.include_router(auth.auth_router)
setup_admin(fast_app)

if __name__ == "__main__":
    uvicorn.run(fast_app, host="127.0.0.1", port=8003)
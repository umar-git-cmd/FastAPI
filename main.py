import fastapi
from mysite.api import users, category, review, product, subcategory, product_image
import uvicorn


shop_app = fastapi.FastAPI(title="Store Project")
shop_app.include_router(users.user_router)
shop_app.include_router(category.category_router)
shop_app.include_router(review.review_router)
shop_app.include_router(product.product_router)
shop_app.include_router(subcategory.subcategory_router)
shop_app.include_router(product_image.product_image_router)

if __name__ == "__main__":
    uvicorn.run(shop_app, host='127.0.0.1', port=8000)
from fastapi import FastAPI
import database

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Store API"}


@app.post("/products")
def add_product(name: str, price: float, quantity: int):
    product_id = database.insert_data(name, price, quantity)
    return {
        "id": product_id,
        "name": name,
        "price": price,
        "quantity": quantity
    }

@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = database.get_item(product_id)

    if product:
        return {
            "id": product[0],
            "name": product[1],
            "price": product[2],
            "quantity": product[3]
        }
    else:
        return {"error": "Product not found"}

@app.get("/products")
def get_all_products():
    return database.get_all_items()

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    rows_deleted = database.delete_item(product_id)

    if rows_deleted:
        return {"message": "Product deleted"}

    return {"error": "Product not found"}

@app.put("/products/{product_id}")
def update_product(
    product_id: int,
    name: str,
    price: float,
    quantity: int
):
    rows_updated = database.update_record(
        product_id, name, price, quantity
    )

    if rows_updated:
        return {"message": "Product updated"}

    return {"error": "Product not found"}

class CartAPI:

    def __init__(self, client):
        self.client = client

    # CREATE CART (POST)
    def create_cart(self, payload):

        response = self.client.post("/carts", data=payload)
        return response

    # GET CART
    def get_cart(self, cart_id):

        response = self.client.get(f"/carts/{cart_id}")
        return response

    # UPDATE CART
    def update_cart(self, cart_id, payload):

        response = self.client.put(f"/carts/{cart_id}", data=payload)
        return response

    # DELETE CART
    def delete_cart(self, cart_id):

        response = self.client.delete(f"/carts/{cart_id}")
        return response
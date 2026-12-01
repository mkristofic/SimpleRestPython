from flask import Flask, Request
from flask_restful import Api

from categories import Categories, CategoriesFilter
from customers import Customers
from employees import Employees
from order_details import OrderDetails
from orders import Orders, OrdersAndDetails
from products import Products
from shippers import Shippers, ShippersFilter
from suppliers import Suppliers

class LenientJSONRequest(Request):
    """Return None instead of 415 when a request has no JSON body.

    flask-restful's reqparse reads request.json for every argument by default,
    and since Werkzeug 2.3 that raises 415 for non-JSON requests (e.g. plain
    GET with query parameters). Malformed JSON bodies still return 400.
    """

    def on_json_loading_failed(self, e):
        if e is None:
            return None
        return super().on_json_loading_failed(e)


app = Flask(__name__)
app.request_class = LenientJSONRequest
api = Api(app)

api.add_resource(Categories, '/categories')
api.add_resource(CategoriesFilter, '/categories/<filter>')
api.add_resource(Customers, '/customers')
api.add_resource(Employees, '/employees')
api.add_resource(OrderDetails, '/order_details')
api.add_resource(Orders, '/orders')
api.add_resource(OrdersAndDetails, '/orders/details')
api.add_resource(Products, '/products')
api.add_resource(Shippers, '/shippers')
api.add_resource(ShippersFilter, '/shippers/<filter>')
api.add_resource(Suppliers, '/suppliers')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port='80')
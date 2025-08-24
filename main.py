import xmlrpc.client
import requests
from urllib.parse import urljoin
import time

# Configuration - Update these values according to your Odoo setup
db = 'aidooit'  # Your Odoo database name
url = 'http://localhost:8069'  # Your Odoo server URL
url_json_rpc = urljoin(url, '/jsonrpc')  # JSON-RPC endpoint
username = 'admin'  # Your Odoo username
password = 'admin'  # Your Odoo password

def get_companies_xmlrpc():
    common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(url))
    common.version()

    uid = common.authenticate(db, username, password, {})
    models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))

    return models.execute_kw(
        db, uid, password, 
        'res.partner', 
        'search_read', 
        [[['is_company', '=', True]]], 
        {
            'fields': ['name', 'country_id'],
        }
    )

def json_rpc(url, method, params):
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": 1,
    }
    headers = {"Content-Type": "application/json"}
    response = requests.post(url, json=payload, headers=headers)
    response.raise_for_status()
    print('############# ', response.json())
    return response.json()['result']

def auth_jsonrpc():
    uid = json_rpc(url_json_rpc, "call", {
        "service": "common",
        "method": "authenticate",
        "args": [db, username, password, {}],
    })
    return uid

def get_companies_jsonrpc():
    uid = auth_jsonrpc()
    result = json_rpc(url_json_rpc, "call", {
        "service": "object",
        "method": "execute_kw",
        "args": [
            db, uid, password,
            'res.partner', 'search_read',
            [[['is_company', '=', True]]],
            {'fields': ['name', 'country_id']}
        ],
    })
    return result

def benchmark(func, n=100):
    times = []
    for i in range(n):
        start = time.perf_counter()
        result = func()
        elapsed = time.perf_counter() - start
        times.append(elapsed)
        print(f"Run {i+1}: {elapsed:.4f} sec, got {len(result)} records")
    avg = sum(times) / len(times)
    print(f"\n>>> {func.__name__}: avg {avg:.4f} sec over {n} runs\n")
    return times

def confirm_sale_order_xmlrpc(order_id):
    common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(url))
    uid = common.authenticate(db, username, password, {})
    models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))

    return models.execute_kw(
        db, uid, password,
        'sale.order', 'action_confirm',
        [[order_id]]
    )


def confirm_sale_order_jsonrpc(order_id):
    uid = auth_jsonrpc()
    result = json_rpc(url_json_rpc, "call", {
        "service": "object",
        "method": "execute_kw",
        "args": [
            db, uid, password,
            'sale.order', 'action_confirm',
            [[order_id]]
        ],
    })
    return result

def delete_sale_order_xmlrpc(order_id):
    common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(url))
    uid = common.authenticate(db, username, password, {})
    models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))

    return models.execute_kw(
        db, uid, password,
        'sale.order', 'unlink',
        [[order_id]]
    )

def delete_sale_order_jsonrpc(order_id):
    uid = auth_jsonrpc()
    result = json_rpc(url_json_rpc, "call", {
        "service": "object",
        "method": "execute_kw",
        "args": [
            db, uid, password,
            'sale.order', 'unlink',
            [[order_id]]
        ],
    })
    return result

if __name__ == '__main__':
    companies = get_companies_xmlrpc()
    print("XML-RPC Companies:", companies)







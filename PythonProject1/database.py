import mysql.connector
from datetime import datetime

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="rdash",
        autocommit = False
    )

def signup(FullName, Email, password):
    db = connect_db()
    cursor = db.cursor()
    sql = "INSERT INTO customer (FullName, Email, password) VALUES (%s, %s, %s)"
    cursor.execute(sql, (FullName, Email, password))
    db.commit()
    db.close()

def login_customer(email, password):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT password FROM customer WHERE Email = %s", (email,))
    result = cursor.fetchone()
    db.close()
    if result and result[0] == password:
        return True, "customer"
    return False, None

def login_admin(email, password):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT Password FROM admin WHERE Email = %s", (email,))
    result = cursor.fetchone()
    db.close()
    if result and result[0] == password:
        return True, "admin"
    return False, None

def customer_info(email):
    conn = connect_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT FullName, Email FROM customer WHERE Email = %s", (email,))
    customer = cur.fetchone()
    conn.close()
    return customer



def get_customer_id_by_email(email):
    db = connect_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT CustomerID FROM customer WHERE Email = %s", (email,))
    result = cursor.fetchone()
    db.close()
    return result['CustomerID'] if result else None


def get_categories():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT CategoryName FROM category")
    result = [row[0] for row in cursor.fetchall()]
    db.close()
    return result


def add_menu_item(MenuItemId, categoryID, Name, Description, Price, Availability, AdminID):
    db = connect_db()
    cursor = db.cursor()
    try:
        cursor.execute("""
            INSERT INTO menu (MenuItemID, CategoryID, Name, Description, Price, Availability, AdminID)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (MenuItemId, categoryID, Name, Description, Price, Availability, AdminID))
        db.commit()
    except Exception as e:
        print("Error adding menu item:", e)
        db.rollback()
    finally:
        db.close()

def view_all_menu_items():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT MenuItemID, Name, Description, Price, Availability FROM menu")
    result = cursor.fetchall()
    db.close()
    return result

def admin_info(admin_email=None):
    db = connect_db()
    cursor = db.cursor(dictionary=True)
    if admin_email:
        cursor.execute("SELECT AdminID, FullName, Email FROM admin WHERE Email = %s", (admin_email,))
    else:
        cursor.execute("SELECT AdminID, FullName, Email FROM admin LIMIT 1")
    result = cursor.fetchone()
    db.close()

    return result if result else {}

def change_menu_status(menu_id, new_status):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("UPDATE menu SET Availability = %s WHERE MenuItemID = %s", (new_status, menu_id))
    db.commit()
    db.close()


def insert_order(customer_id, total_amount, db=None):
    own_db = False
    if db is None:
        db = connect_db()
        own_db = True

    cursor = db.cursor()
    now = datetime.now()
    cursor.execute("""
        INSERT INTO `order` (CustomerID, OrderDate, Status, TotalAmount)
        VALUES (%s, %s, %s, %s)
    """, (customer_id, now, "Pending", total_amount))

    order_id = cursor.lastrowid

    if own_db:
        db.commit()
        db.close()

    return order_id


def insert_order_item(order_id, menu_item_id, customer_id, quantity, subtotal, db=None):
    own_db = False
    if db is None:
        db = connect_db()
        own_db = True

    cursor = db.cursor()

    if isinstance(menu_item_id, int):
        menu_item_id = f"M{menu_item_id:05d}"

    cursor.execute("""
        INSERT INTO orderitem (OrderID, MenuItemID, CustomerID, Quantity, Subtotal)
        VALUES (%s, %s, %s, %s, %s)
    """, (order_id, menu_item_id, customer_id, quantity, subtotal))

    if own_db:
        db.commit()
        db.close()

def view_all_orders():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("""
        SELECT o.OrderID, o.CustomerID, o.Status, o.TotalAmount
        FROM `order` o
        ORDER BY o.OrderDate DESC
    """)
    result = cursor.fetchall()
    db.close()
    return result

def change_order_status(orderID, status):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("UPDATE `order` SET Status = %s WHERE OrderID = %s", (status, orderID))
    db.commit()
    db.close()

def get_order_items(OrderId):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("""
        SELECT m.MenuItemID, m.Name, oi.Quantity, oi.Subtotal, oi.CustomerID
        FROM orderitem oi
        JOIN menu m ON oi.MenuItemID = m.MenuItemID
        WHERE oi.OrderID = %s
    """, (OrderId,))
    result = cursor.fetchall()
    db.close()
    return result

def get_sales_summary():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*), SUM(TotalAmount) FROM `order` WHERE Status='Completed'")
    result = cursor.fetchone()
    db.close()
    return {
        "total_orders": result[0] or 0,
        "total_sales": result[1] or 0
    }

def get_top_selling_items():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("""
        SELECT m.Name, SUM(oi.Quantity) as total_sold
        FROM orderitem oi
        JOIN menu m ON oi.MenuItemID = m.MenuItemID
        GROUP BY m.MenuItemID
        ORDER BY total_sold DESC
        LIMIT 5
    """)
    result = cursor.fetchall()
    db.close()
    return result

def load_from_db(category=None):
    db = connect_db()
    cursor = db.cursor()
    try:
        if category:
            cursor.execute("""
                SELECT m.MenuItemID, m.Name, m.Price, m.Description, i.Image_path
                FROM menu m
                JOIN category c ON m.CategoryID = c.CategoryID
                LEFT JOIN images i ON m.MenuItemID = i.MenuItemID
                WHERE m.Availability = 'Available' AND c.CategoryName = %s
            """, (category.strip(),))
        else:
            cursor.execute("""
                SELECT m.MenuItemID, m.Name, m.Price, m.Description, i.Image_path
                FROM menu m
                LEFT JOIN images i ON m.MenuItemID = i.MenuItemID
                WHERE m.Availability = 'Available'
            """)
        rows = cursor.fetchall()
        return [{
            "id": menu_id,
            "name": name,
            "price": float(price),
            "desc": desc,
            "img": img if img else r"C:\Users\cgmsyl\Downloads\placeholder.png"
        } for menu_id, name, price, desc, img in rows]
    except Exception as e:
        print("Error loading from DB:", e)
        return []
    finally:
        db.close()

def insert_payment(order_id, customer_id, amount, method="Cash", status="Paid"):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO payment (OrderID, CustomerID, Amount, Method, Status, PaymentDate)
        VALUES (%s, %s, %s, %s, %s, NOW())
    """, (order_id, customer_id, amount, method, status))
    db.commit()
    payment_id = cursor.lastrowid
    db.close()
    return payment_id


def insert_receipt(order_id, customer_id, payment_id):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO receipt (OrderID, CustomerID, PaymentID, TotalAmount, TimeStamp)
        VALUES (%s, %s, %s, (SELECT TotalAmount FROM `order` WHERE OrderID = %s), NOW())
    """, (order_id, customer_id, payment_id, order_id))
    db.commit()
    receipt_id = cursor.lastrowid
    db.close()
    return receipt_id


def process_order(customer_id, cart_items, total_amount):
    db = connect_db()
    try:
        cursor = db.cursor()
        now = datetime.now()
        cursor.execute("""
            INSERT INTO `order` (CustomerID, OrderDate, Status, TotalAmount)
            VALUES (%s, %s, %s, %s)
        """, (customer_id, now, "Pending", total_amount))
        order_id = cursor.lastrowid

        for item in cart_items:
            menu_item_id = item["id"]
            subtotal = float(item["price"]) * item["quantity"]
            cursor.execute("""
                INSERT INTO orderitem (OrderID, MenuItemID, CustomerID, Quantity, Subtotal)
                VALUES (%s, %s, %s, %s, %s)
            """, (order_id, menu_item_id, customer_id, item["quantity"], subtotal))

        db.commit()
        print(f"Order {order_id} and items saved successfully.")
        return order_id

    except Exception as e:
        db.rollback()
        print("Failed to save order:", e)
        return None

    finally:
        db.close()

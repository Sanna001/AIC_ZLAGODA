# тут короче ми створюємо таблички баз даних 
import sqlite3
conn = sqlite3.connect("zlagoda.db") #автоматично створить файл бд коли запустимо
cursor = conn.cursor() # дозволяє керувати бд, створювати таблиці, додавати дані і тд
cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute('''
CREATE TABLE IF NOT EXISTS Category(
            category_number INTEGER PRIMARY KEY,
            category_name TEXT NOT NULL );

''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Product(
            id_product INTEGER PRIMARY KEY,
            category_number INTEGER,
            product_name TEXT NOT NULL, 
            characteristics TEXT,
            FOREIGN KEY (category_number) REFERENCES Category(category_number)
            );

''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Employee(
            id_employee TEXT PRIMARY KEY,
            empl_surname TEXT NOT NULL,
            empl_name TEXT NOT NULL,
            empl_patronymic TEXT,
            empl_role TEXT NOT NULL,
            salary REAL NOT NULL,
            date_of_birth TEXT NOT NULL,
            date_of_start TEXT NOT NULL,
            phone_number TEXT NOT NULL,
            city TEXT NOT NULL,
            street TEXT NOT NULL,
            zip_code TEXT NOT NULL);

''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Customer_Card(
            card_number TEXT PRIMARY KEY,
            cust_surname TEXT NOT NULL,
            cust_name TEXT NOT NULL,
            cust_patronymic TEXT,
            phone_number TEXT NOT NULL,
            city TEXT,
            street TEXT,
            zip_code TEXT,
            percent INTEGER NOT NULL );

''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Check(
            check_number TEXT PRIMARY KEY,
            id_employee TEXT,
            card_number TEXT, 
            print_date TEXT NOT NULL,
            sum_total REAL NOT NULL,
            vat INTEGER NOT NULL,
            FOREIGN KEY (id_employee) REFERENCES Employee(id_employee),
            FOREIGN KEY (card_number) REFERENCES Customer_Card(card_number)
            );

''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Store_Product(
            UPC TEXT PRIMARY KEY,
            UPC_prom TEXT,
            id_product INTEGER NOT NULL,
            selling_price REAL NOT NULL,
            products_number INTEGER NOT NULL,
            promotional_product INTEGER NOT NULL,
            FOREIGN KEY (UPC_prom) REFERENCES Store_Product(UPC)
                 ON UPDATE CASCADE
                 ON DELETE SET NULL,
            FOREIGN KEY (id_product) REFERENCES Product(id_product)
                 ON UPDATE CASCADE
            
             );

''')
# в промошинал_продакт 1-є акція, 0 - нема, бо в бд немає булеана 
# FOREIGN KEY UPC_prom REFERENCES запитай у когось як вони це робили

cursor.execute('''
CREATE TABLE IF NOT EXISTS Sale(
            UPC TEXT,
            check_number TEXT,
            product_number INTEGER NOT NULL,
            selling_price DOUBLE NOT NULL,
            PRIMARY KEY (UPC, check_number), 
            FOREIGN KEY (UPC) REFERENCES Store_Product(UPC),
            FOREIGN KEY (check_number) REFERENCES Check(check_number)
                );
''')

# Category (3)
cursor.execute("INSERT INTO Category VALUES (1, 'Baverages')")
cursor.execute("INSERT INTO Category VALUES (2, 'Fruits')")
cursor.execute("INSERT INTO Category VALUES (3, 'Vagetables')")

#Products one for every category
cursor.execute("INSERT INTO Product VALUES (1001, 1, 'Pepsi zero', 'Pepsi without shugar 500ml')")
cursor.execute("INSERT INTO Product VALUES (1002, 2, 'Dragon-fruit', 'Sweet')")
cursor.execute("INSERT INTO Product VALUES (1003, 3, 'Baby-carrot', 'bbay carrot big pack 700g')")

#Employees
cursor.execute("INSERT INTO Employee VALUES (E100, 'Gevalo', 'Liza', 'Romanivna', 'Manager', 45000, '09-09-2000', '01-10-2024', '+380973349688', 'Kyiv', 'Johna McCana 31a', '31045')")
cursor.execute("INSERT INTO Employee VALUES (E101, ' Vus', 'Sofia', 'Oleksiivna', 'Cashier', 20000, '02-06-1999', '12-05-2025', '+380675550310', 'Kyiv', 'Velyka Vasylkivska 67', '31065')")

#Customers
cursor.execute("INSERT INTO Customer_Card VALUES (CC100, 'Afanasieva', 'Maria', 'Mykolaivna', '+380970543673', 'Kyiv', 'Tarasa Shevchenka 12B', '31021')")
cursor.execute("INSERT INTO Customer_Card VALUES (CC101, 'Pavelko', 'Olha', 'Ivanivna', '+380665445123', 'Kyiv', 'Ioana Pavla2 11', '31034')")

#Checks
cursor.execute("INSERT INTO Check VALUES (CH1000, E101, CC100, '11-06-2026', 103.2, 17.2)")
cursor.execute("INSERT INTO Check VALUES (CH1001, 'E101', 'CC101', '12-06-2026', 294, 49)")

#Store-product
cursor.execute("INSERT INTO Store_Product VALUES ('UPC0001', NULL, 1001, 43, 12, 0)")
cursor.execute("INSERT INTO Store_Product VALUES ('UPC0002', NULL, 1002, 150, 15, 0)")
cursor.execute("INSERT INTO Store_Product VALUES ('UPC0003', NULL, 1003, 95, 30, 0)")

#Sale
cursor.execute("INSERT INTO Sale VALUES ('UPC0001', CH1000, 2, 43)")
cursor.execute("INSERT INTO Sale VALUES ('UPC0002', CH1001, 1, 150)")
cursor.execute("INSERT INTO Sale VALUES ('UPC0003', CH1001, 1, 95)")








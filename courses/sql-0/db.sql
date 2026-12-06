CREATE TABLE customers(cust_id INTEGER PRIMARY KEY, name TEXT, country TEXT);
CREATE TABLE products(sku TEXT PRIMARY KEY, name TEXT, category TEXT, unit_cost REAL);
CREATE TABLE orders(order_id INTEGER PRIMARY KEY, cust_id INTEGER, order_date TEXT, status TEXT);
CREATE TABLE order_lines(order_id INTEGER, line_no INTEGER, sku TEXT, qty INTEGER, unit_price REAL);
CREATE TABLE inventory(sku TEXT, warehouse TEXT, on_hand INTEGER, stock_status TEXT);
INSERT INTO customers VALUES (1,'Alpha Pharmacy','SG'),(2,'Beta Clinic','SG'),(3,'Gamma Trading','MY'),
  (4,'Delta Retail','MY'),(5,'Echo Health','SG'),(6,'Foxtrot Store',NULL);
INSERT INTO products VALUES ('BP100','Arm BP Monitor','BP',30.0),('BP200','Wrist BP Monitor','BP',22.0),
  ('TH10','Thermometer','TEMP',4.0),('NB50','Nebulizer','NEB',35.0),('MS01','Massager','PAIN',18.0),('OLD9','Old Model','BP',10.0);
INSERT INTO orders VALUES (101,1,'2026-09-01','SHIPPED'),(102,1,'2026-09-03','SHIPPED'),(103,2,'2026-09-03','OPEN'),
  (104,3,'2026-09-05','SHIPPED'),(105,3,'2026-09-12','CANCELLED'),(106,4,'2026-09-15','OPEN'),
  (107,5,'2026-09-20','SHIPPED'),(108,2,'2026-09-22','SHIPPED'),(109,9,'2026-09-25','OPEN');
INSERT INTO order_lines VALUES (101,1,'BP100',10,55.0),(101,2,'TH10',50,9.0),(102,1,'BP200',20,40.0),
  (103,1,'NB50',5,70.0),(104,1,'BP100',8,56.0),(104,2,'MS01',10,35.0),(105,1,'TH10',100,9.0),
  (106,1,'BP200',15,41.0),(106,2,'TH10',30,9.5),(107,1,'NB50',10,69.0),(107,2,'BP100',12,55.0),
  (108,1,'MS01',6,36.0),(108,2,'XX99',2,10.0),(109,1,'BP100',4,55.0);
INSERT INTO inventory VALUES ('BP100','SG-WH',120,'AVAIL'),('BP100','SG-WH',30,'QUAR'),('BP200','SG-WH',200,'AVAIL'),
  ('TH10','SG-WH',500,'AVAIL'),('NB50','MY-WH',40,'AVAIL'),('MS01','MY-WH',0,'AVAIL'),
  ('BP200','MY-WH',25,'QUAR'),('OLD9','SG-WH',15,'AVAIL');

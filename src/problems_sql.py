# SQL problems for the DE practice site. Each dict is emitted to JSON.
SQL = []

SQL.append(dict(
 id="sql-never-ordered", title="Customers who never ordered", lang="sql", difficulty="Easy",
 topics=["SQL-JOIN"],
 prompt="""<p>Marketing wants to win back signups who never placed an order. Return <code>customer_id</code> and <code>name</code> for every customer with no rows in <code>orders</code>.</p>
<p>Watch out: some orders were loaded without a customer.</p>""",
 setup="""CREATE TABLE customers (customer_id INTEGER, name VARCHAR, signup_date DATE);
INSERT INTO customers VALUES (1,'Ava','2026-01-03'),(2,'Ben','2026-01-05'),(3,'Chloe','2026-01-09'),(4,'Dev','2026-02-01'),(5,'Elena','2026-02-14'),(6,'Farid','2026-03-02');
CREATE TABLE orders (order_id INTEGER, customer_id INTEGER, order_date DATE, amount DOUBLE);
INSERT INTO orders VALUES (101,1,'2026-01-10',40.0),(102,1,'2026-02-11',25.5),(103,3,'2026-01-20',99.0),(104,NULL,'2026-02-02',12.0),(105,5,'2026-02-20',60.0),(106,3,'2026-03-01',15.0);""",
 tables=["customers","orders"],
 starter="SELECT c.customer_id, c.name\nFROM customers c\n-- your join here\n",
 solution="""SELECT c.customer_id, c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL;""",
 hints=["A LEFT JOIN keeps every customer, and the order columns are NULL when there is no match.",
        "If you used NOT IN (SELECT customer_id FROM orders), the NULL customer_id makes it return nothing. Use NOT EXISTS or a LEFT JOIN instead."],
 ordered=False))

SQL.append(dict(
 id="sql-duplicate-ids", title="Duplicate customer IDs", lang="sql", difficulty="Easy",
 topics=["SQL-AGG","SQL-DEDUP"],
 prompt="""<p>The CRM export should have one row per <code>cust_id</code>, but the load ran more than once. Return each <code>cust_id</code> that appears more than once, with the number of rows as <code>dup_count</code>.</p>
<p>Sort by <code>dup_count</code> descending, then <code>cust_id</code> ascending.</p>""",
 setup="""CREATE TABLE crm_customers (cust_id INTEGER, email VARCHAR, loaded_at TIMESTAMP);
INSERT INTO crm_customers VALUES
 (10,'a@x.com','2026-04-01 02:00'),(11,'b@x.com','2026-04-01 02:00'),(10,'a@x.com','2026-04-02 02:00'),
 (12,'c@x.com','2026-04-01 02:00'),(13,'d@x.com','2026-04-01 02:00'),(11,'b@x.com','2026-04-02 02:00'),
 (10,'a@x.com','2026-04-03 02:00'),(14,'e@x.com','2026-04-02 02:00'),(13,'d2@x.com','2026-04-03 02:00');""",
 tables=["crm_customers"],
 starter="SELECT cust_id\nFROM crm_customers\n",
 solution="""SELECT cust_id, COUNT(*) AS dup_count
FROM crm_customers
GROUP BY cust_id
HAVING COUNT(*) > 1
ORDER BY dup_count DESC, cust_id;""",
 hints=["GROUP BY the key and count rows per group.","Filter groups with HAVING, not WHERE."],
 ordered=True))

SQL.append(dict(
 id="sql-confirm-rate", title="Text confirmation rate per day", lang="sql", difficulty="Easy",
 topics=["SQL-JOIN","SQL-AGG"],
 prompt="""<p>We send a confirmation text to every new user. For each <code>sent_date</code>, return <code>sent_count</code>, <code>confirmed_count</code> and <code>confirm_rate</code> (confirmed as a percent of sent, rounded to 1 decimal).</p>
<p>Some users tapped the confirm link twice, so <code>sms_confirmations</code> can hold more than one row per text. Sort by <code>sent_date</code>.</p>""",
 setup="""CREATE TABLE sms_sent (sms_id INTEGER, user_id INTEGER, sent_date DATE);
INSERT INTO sms_sent VALUES (1,100,'2026-05-01'),(2,101,'2026-05-01'),(3,102,'2026-05-01'),(4,103,'2026-05-02'),(5,104,'2026-05-02'),(6,105,'2026-05-03'),(7,106,'2026-05-03'),(8,107,'2026-05-03');
CREATE TABLE sms_confirmations (sms_id INTEGER, confirmed_at TIMESTAMP);
INSERT INTO sms_confirmations VALUES (1,'2026-05-01 09:00'),(1,'2026-05-01 09:01'),(3,'2026-05-01 12:00'),(4,'2026-05-03 08:00'),(6,'2026-05-03 10:00'),(7,'2026-05-03 11:00'),(7,'2026-05-03 11:05'),(8,'2026-05-04 07:00');""",
 tables=["sms_sent","sms_confirmations"],
 starter="SELECT s.sent_date\nFROM sms_sent s\n",
 solution="""SELECT s.sent_date,
       COUNT(DISTINCT s.sms_id) AS sent_count,
       COUNT(DISTINCT c.sms_id) AS confirmed_count,
       ROUND(100.0 * COUNT(DISTINCT c.sms_id) / COUNT(DISTINCT s.sms_id), 1) AS confirm_rate
FROM sms_sent s
LEFT JOIN sms_confirmations c ON c.sms_id = s.sms_id
GROUP BY s.sent_date
ORDER BY s.sent_date;""",
 hints=["A LEFT JOIN keeps texts that were never confirmed.","Duplicate confirmations multiply rows. COUNT(DISTINCT ...) counts each text once."],
 ordered=True))

SQL.append(dict(
 id="sql-missing-fields", title="Rows missing two or more fields", lang="sql", difficulty="Easy",
 topics=["SQL-NULL"],
 prompt="""<p>A signup form feed is messy. Treat <code>NULL</code> and empty or blank strings as missing. Return <code>id</code>, <code>missing_count</code> (how many of <code>email</code>, <code>phone</code>, <code>country</code> are missing) and <code>age</code> as an integer for rows where <code>missing_count</code> is 2 or more.</p>
<p><code>age_text</code> may have spaces or junk; return <code>NULL</code> when it isn't a number.</p>""",
 setup="""CREATE TABLE raw_signups (id INTEGER, email VARCHAR, phone VARCHAR, country VARCHAR, age_text VARCHAR);
INSERT INTO raw_signups VALUES
 (1,'a@x.com','555-0101','US','34'),(2,NULL,'','CA',' 27'),(3,'c@x.com',NULL,NULL,'unknown'),
 (4,'  ',NULL,'US','41'),(5,NULL,NULL,NULL,NULL),(6,'f@x.com','555-0106','','19'),(7,'',' ','MX','52 ');""",
 tables=["raw_signups"],
 starter="SELECT id\nFROM raw_signups\n",
 solution="""SELECT id, missing_count, age FROM (
  SELECT id,
    (CASE WHEN NULLIF(TRIM(email), '') IS NULL THEN 1 ELSE 0 END)
  + (CASE WHEN NULLIF(TRIM(phone), '') IS NULL THEN 1 ELSE 0 END)
  + (CASE WHEN NULLIF(TRIM(country), '') IS NULL THEN 1 ELSE 0 END) AS missing_count,
    TRY_CAST(TRIM(age_text) AS INTEGER) AS age
  FROM raw_signups
) t
WHERE missing_count >= 2;""",
 hints=["NULLIF(TRIM(col), '') turns blank strings into NULL so one check covers both.","TRY_CAST returns NULL instead of failing on values like 'unknown'."],
 ordered=False))

SQL.append(dict(
 id="sql-top3-category", title="Top 3 products by revenue in each category", lang="sql", difficulty="Medium",
 topics=["SQL-WIN","SQL-CTE"],
 prompt="""<p>Return the top 3 products by revenue (<code>qty * unit_price</code>) in each category, as <code>category</code>, <code>name</code>, <code>revenue</code>, <code>rnk</code>.</p>
<p>Use <code>RANK()</code>, so products tied on revenue share a rank and all of them are kept if the rank is 3 or less.</p>""",
 setup="""CREATE TABLE products (product_id INTEGER, category VARCHAR, name VARCHAR);
INSERT INTO products VALUES (1,'Audio','Earbuds'),(2,'Audio','Speaker'),(3,'Audio','Headphones'),(4,'Audio','Cable'),(5,'Audio','Soundbar'),
 (6,'Home','Lamp'),(7,'Home','Rug'),(8,'Home','Clock'),(9,'Home','Vase');
CREATE TABLE order_items (order_id INTEGER, product_id INTEGER, qty INTEGER, unit_price DOUBLE);
INSERT INTO order_items VALUES (1,1,2,50),(2,2,1,120),(3,3,1,200),(4,4,10,5),(5,5,1,300),(6,1,1,50),(7,2,1,120),
 (8,6,2,40),(9,7,1,150),(10,8,3,20),(11,9,1,60),(12,6,1,40),(13,8,1,20);""",
 tables=["products","order_items"],
 starter="WITH revenue AS (\n  SELECT ...\n)\nSELECT *\nFROM revenue\n",
 solution="""WITH revenue AS (
  SELECT p.category, p.name, SUM(oi.qty * oi.unit_price) AS revenue
  FROM order_items oi JOIN products p USING (product_id)
  GROUP BY p.category, p.name
), ranked AS (
  SELECT *, RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS rnk
  FROM revenue
)
SELECT category, name, revenue, rnk FROM ranked WHERE rnk <= 3;""",
 hints=["Aggregate revenue per product first, then rank in a second step.","Window functions run after GROUP BY, and you can't filter on them in WHERE of the same query, so wrap it in a CTE (or use QUALIFY in DuckDB)."],
 ordered=False))

SQL.append(dict(
 id="sql-mom-revenue", title="Month over month revenue change", lang="sql", difficulty="Medium",
 topics=["SQL-WIN","SQL-DATE"],
 prompt="""<p>Finance wants monthly revenue from completed orders. Return <code>month</code> (first day of the month, as a DATE), <code>revenue</code>, <code>prev_revenue</code> and <code>pct_change</code> (percent change from the previous month, rounded to 1 decimal; NULL for the first month).</p>
<p>Exclude orders with status <code>'cancelled'</code>. Sort by month.</p>""",
 setup="""CREATE TABLE orders (order_id INTEGER, order_ts TIMESTAMP, amount DOUBLE, status VARCHAR);
INSERT INTO orders VALUES (1,'2026-01-03 10:00',100,'complete'),(2,'2026-01-15 12:30',250,'complete'),(3,'2026-01-31 23:59',50,'cancelled'),
 (4,'2026-02-01 00:05',200,'complete'),(5,'2026-02-20 08:00',100,'complete'),(6,'2026-03-05 09:00',600,'complete'),
 (7,'2026-03-30 18:00',90,'cancelled'),(8,'2026-04-10 14:00',330,'complete');""",
 tables=["orders"],
 starter="SELECT DATE_TRUNC('month', order_ts) AS month\nFROM orders\n",
 solution="""WITH monthly AS (
  SELECT CAST(DATE_TRUNC('month', order_ts) AS DATE) AS month, SUM(amount) AS revenue
  FROM orders WHERE status <> 'cancelled'
  GROUP BY 1
)
SELECT month, revenue,
       LAG(revenue) OVER (ORDER BY month) AS prev_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 1) AS pct_change
FROM monthly
ORDER BY month;""",
 hints=["Aggregate to one row per month first.","LAG(revenue) OVER (ORDER BY month) gives the previous month's value."],
 ordered=True))

SQL.append(dict(
 id="sql-latest-record", title="Latest version of each record", lang="sql", difficulty="Medium",
 topics=["SQL-DEDUP","SQL-WIN"],
 prompt="""<p><code>customer_changes</code> is a change log from the app database: <code>op</code> is <code>I</code> (insert), <code>U</code> (update) or <code>D</code> (delete). Rebuild the current state: one row per customer with their latest <code>email</code> and <code>city</code>.</p>
<p>Leave out customers whose latest change is a delete. Return <code>customer_id</code>, <code>email</code>, <code>city</code>.</p>""",
 setup="""CREATE TABLE customer_changes (customer_id INTEGER, email VARCHAR, city VARCHAR, op VARCHAR, updated_at TIMESTAMP);
INSERT INTO customer_changes VALUES
 (1,'ava@x.com','Austin','I','2026-01-01 09:00'),(1,'ava@x.com','Denver','U','2026-02-01 09:00'),
 (2,'ben@x.com','Boston','I','2026-01-02 10:00'),(2,'ben@x.com','Boston','D','2026-03-01 10:00'),
 (3,'cy@x.com','Chicago','I','2026-01-05 11:00'),(3,'cy@new.com','Chicago','U','2026-01-20 11:00'),(3,'cy@new.com','Seattle','U','2026-04-01 11:00'),
 (4,'dee@x.com','Miami','I','2026-03-15 08:00'),
 (5,'eli@x.com','Reno','I','2026-01-01 08:00'),(5,'eli@x.com','Reno','D','2026-02-01 08:00'),(5,'eli@back.com','Reno','I','2026-05-01 08:00');""",
 tables=["customer_changes"],
 starter="SELECT customer_id, email, city\nFROM customer_changes\n",
 solution="""SELECT customer_id, email, city
FROM (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC) AS rn
  FROM customer_changes
) t
WHERE rn = 1 AND op <> 'D';""",
 hints=["ROW_NUMBER() partitioned by the key and ordered by updated_at DESC marks the latest row as 1.","Filter deletes after picking the latest row, not before. Customer 5 was deleted and then came back."],
 ordered=False))

SQL.append(dict(
 id="sql-login-streak", title="Longest login streak per user", lang="sql", difficulty="Hard",
 topics=["SQL-GAPS"],
 prompt="""<p>Return each user's longest run of consecutive calendar days with at least one login, as <code>user_id</code> and <code>longest_streak</code> (in days). Users can log in several times a day.</p>
<p>Sort by <code>user_id</code>.</p>""",
 setup="""CREATE TABLE logins (user_id INTEGER, login_ts TIMESTAMP);
INSERT INTO logins VALUES
 (1,'2026-06-01 08:00'),(1,'2026-06-01 21:00'),(1,'2026-06-02 09:00'),(1,'2026-06-03 07:30'),(1,'2026-06-05 10:00'),(1,'2026-06-06 10:00'),
 (2,'2026-06-01 12:00'),(2,'2026-06-03 12:00'),(2,'2026-06-04 12:00'),(2,'2026-06-05 12:00'),(2,'2026-06-06 12:00'),
 (3,'2026-06-10 23:59'),
 (4,'2026-05-31 22:00'),(4,'2026-06-01 01:00'),(4,'2026-06-02 06:00');""",
 tables=["logins"],
 starter="WITH days AS (\n  SELECT DISTINCT user_id, CAST(login_ts AS DATE) AS d\n  FROM logins\n)\nSELECT *\nFROM days\n",
 solution="""WITH days AS (
  SELECT DISTINCT user_id, CAST(login_ts AS DATE) AS d FROM logins
), grp AS (
  SELECT user_id, d,
         d - CAST(ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY d) AS INTEGER) AS island
  FROM days
)
SELECT user_id, MAX(cnt) AS longest_streak
FROM (SELECT user_id, island, COUNT(*) AS cnt FROM grp GROUP BY user_id, island) s
GROUP BY user_id
ORDER BY user_id;""",
 hints=["First reduce to one row per user per day.","Gaps and islands: date minus ROW_NUMBER() is constant within a run of consecutive days. Group by that value."],
 ordered=True))

SQL.append(dict(
 id="sql-upsert-batch", title="Apply a daily batch without duplicates", lang="sql", difficulty="Medium",
 topics=["PIPE-UPSERT","PIPE-IDEM"],
 prompt="""<p>Each night, <code>staging_products</code> receives product changes. Write the statements that apply it to <code>dim_product</code>:</p>
<ul><li>Existing products get the new <code>name</code> and <code>price</code>; new products are inserted.</li>
<li>Staging can hold several versions of one product. Use the one with the latest <code>extracted_at</code>.</li>
<li>Set <code>updated_at</code> to that version's <code>extracted_at</code>.</li>
<li>Your script must be <strong>idempotent</strong>: the checker runs it twice and the result must be the same.</li></ul>
<p>The checker then compares <code>SELECT * FROM dim_product ORDER BY product_id</code>.</p>""",
 setup="""CREATE TABLE dim_product (product_id INTEGER PRIMARY KEY, name VARCHAR, price DOUBLE, updated_at TIMESTAMP);
INSERT INTO dim_product VALUES (1,'Desk',199.0,'2026-06-01 00:00'),(2,'Chair',89.0,'2026-06-01 00:00'),(3,'Lamp',25.0,'2026-06-01 00:00');
CREATE TABLE staging_products (product_id INTEGER, name VARCHAR, price DOUBLE, extracted_at TIMESTAMP);
INSERT INTO staging_products VALUES (2,'Chair',79.0,'2026-06-10 01:00'),(2,'Office chair',84.0,'2026-06-10 03:00'),
 (4,'Monitor arm',45.0,'2026-06-10 02:00'),(5,'Footrest',30.0,'2026-06-10 02:00'),(5,'Footrest',32.0,'2026-06-10 01:00');""",
 tables=["dim_product","staging_products"],
 check=["SELECT * FROM dim_product ORDER BY product_id"],
 run_twice=True,
 starter="-- Step 1: pick the latest version of each product in staging\n\n-- Step 2: update existing products\n\n-- Step 3: insert new products\n",
 solution="""CREATE OR REPLACE TEMP TABLE latest AS
SELECT product_id, name, price, extracted_at
FROM staging_products
QUALIFY ROW_NUMBER() OVER (PARTITION BY product_id ORDER BY extracted_at DESC) = 1;

UPDATE dim_product AS t
SET name = l.name, price = l.price, updated_at = l.extracted_at
FROM latest AS l
WHERE t.product_id = l.product_id;

INSERT INTO dim_product
SELECT product_id, name, price, extracted_at
FROM latest AS l
WHERE NOT EXISTS (SELECT 1 FROM dim_product t WHERE t.product_id = l.product_id);""",
 hints=["Deduplicate staging first, or the same product is applied twice in one run.","Update matches, then insert only rows that don't exist yet. A plain INSERT of everything breaks idempotency (and the primary key). INSERT ... ON CONFLICT (product_id) DO UPDATE also works."],
 ordered=True))

SQL.append(dict(
 id="sql-scd2", title="Build a Type 2 customer dimension", lang="sql", difficulty="Hard",
 topics=["PIPE-SCD"],
 prompt="""<p><code>dim_customer</code> is a Type 2 slowly changing dimension. Apply today's <code>customers_snapshot</code>, taken on the date in <code>batch_info.snapshot_date</code>:</p>
<ul><li>If a customer's <code>city</code> or <code>tier</code> changed: close the current row (<code>valid_to</code> = snapshot date minus 1 day, <code>is_current</code> = false) and insert a new current row with <code>valid_from</code> = snapshot date.</li>
<li>New customers get a new current row. Unchanged customers and customers missing from the snapshot stay as they are.</li>
<li>Current rows have <code>valid_to = DATE '9999-12-31'</code>. New <code>customer_sk</code> values continue from the current maximum.</li></ul>
<p>The checker compares <code>customer_id, city, tier, valid_from, valid_to, is_current</code> ordered by <code>customer_id, valid_from</code>.</p>""",
 setup="""CREATE TABLE dim_customer (customer_sk INTEGER, customer_id INTEGER, city VARCHAR, tier VARCHAR, valid_from DATE, valid_to DATE, is_current BOOLEAN);
INSERT INTO dim_customer VALUES
 (1,100,'Austin','silver','2025-01-01','2025-12-31',false),(2,100,'Austin','gold','2026-01-01','9999-12-31',true),
 (3,101,'Boston','bronze','2025-06-01','9999-12-31',true),(4,102,'Chicago','gold','2025-06-01','9999-12-31',true),
 (5,103,'Denver','silver','2025-08-01','9999-12-31',true);
CREATE TABLE customers_snapshot (customer_id INTEGER, city VARCHAR, tier VARCHAR);
INSERT INTO customers_snapshot VALUES (100,'Austin','gold'),(101,'Boston','silver'),(102,'Seattle','gold'),(104,'Miami','bronze');
CREATE TABLE batch_info (snapshot_date DATE);
INSERT INTO batch_info VALUES ('2026-07-01');""",
 tables=["dim_customer","customers_snapshot","batch_info"],
 check=["SELECT customer_id, city, tier, valid_from, valid_to, is_current FROM dim_customer ORDER BY customer_id, valid_from"],
 starter="-- 1. Find new and changed customers (compare against current rows only)\n\n-- 2. Close the current rows of changed customers\n\n-- 3. Insert new current rows\n",
 solution="""CREATE OR REPLACE TEMP TABLE changes AS
SELECT s.*
FROM customers_snapshot s
LEFT JOIN dim_customer d ON d.customer_id = s.customer_id AND d.is_current
WHERE d.customer_id IS NULL
   OR d.city IS DISTINCT FROM s.city
   OR d.tier IS DISTINCT FROM s.tier;

UPDATE dim_customer AS d
SET valid_to = (SELECT snapshot_date FROM batch_info) - 1, is_current = false
FROM changes c
WHERE d.customer_id = c.customer_id AND d.is_current;

INSERT INTO dim_customer
SELECT (SELECT MAX(customer_sk) FROM dim_customer) + ROW_NUMBER() OVER (ORDER BY customer_id),
       customer_id, city, tier,
       (SELECT snapshot_date FROM batch_info), DATE '9999-12-31', true
FROM changes;""",
 hints=["Find the changes first and save them (a temp table works). Once you close rows, you can't tell what changed anymore.","Compare only against rows where is_current is true. IS DISTINCT FROM handles NULLs safely."],
 ordered=True))

SQL.append(dict(
 id="sql-star-schema", title="Design a star schema for orders", lang="sql", difficulty="Medium",
 topics=["MOD-STAR"],
 prompt="""<p><code>raw_orders</code> is a flat export with one row per order line. Model it as a star schema by creating and filling these tables:</p>
<ul><li><code>dim_customer(customer_key, email, name, region)</code>: one row per customer email.</li>
<li><code>dim_product(product_key, sku, name, category)</code>: one row per SKU.</li>
<li><code>fact_order_line(order_id, order_date, customer_key, product_key, qty, revenue)</code>: one row per order line, with <code>revenue = qty * unit_price</code>.</li></ul>
<p>The checker counts rows in each table and runs a revenue by region and category report through your joins. Before you start, decide the grain of the fact table and which columns belong in each dimension.</p>""",
 setup="""CREATE TABLE raw_orders (order_id INTEGER, order_date DATE, customer_email VARCHAR, customer_name VARCHAR, customer_region VARCHAR, product_sku VARCHAR, product_name VARCHAR, category VARCHAR, qty INTEGER, unit_price DOUBLE);
INSERT INTO raw_orders VALUES
 (1,'2026-08-01','ava@x.com','Ava','West','SKU-1','Kettle','Kitchen',1,30.0),(1,'2026-08-01','ava@x.com','Ava','West','SKU-2','Mug','Kitchen',4,8.0),
 (2,'2026-08-02','ben@x.com','Ben','East','SKU-3','Desk lamp','Office',2,22.5),(3,'2026-08-02','cy@x.com','Cy','East','SKU-1','Kettle','Kitchen',1,30.0),
 (4,'2026-08-03','ava@x.com','Ava','West','SKU-4','Notebook','Office',5,3.0),(5,'2026-08-04','dee@x.com','Dee','South','SKU-2','Mug','Kitchen',2,8.0),
 (5,'2026-08-04','dee@x.com','Dee','South','SKU-3','Desk lamp','Office',1,22.5),(6,'2026-08-05','ben@x.com','Ben','East','SKU-4','Notebook','Office',10,3.0);""",
 tables=["raw_orders"],
 check=["SELECT (SELECT COUNT(*) FROM dim_customer) AS customers, (SELECT COUNT(*) FROM dim_product) AS products, (SELECT COUNT(*) FROM fact_order_line) AS fact_rows",
        "SELECT c.region, p.category, SUM(f.revenue) AS revenue, COUNT(DISTINCT f.order_id) AS orders FROM fact_order_line f JOIN dim_customer c ON c.customer_key = f.customer_key JOIN dim_product p ON p.product_key = f.product_key GROUP BY c.region, p.category ORDER BY c.region, p.category"],
 starter="CREATE TABLE dim_customer AS\nSELECT ...;\n\nCREATE TABLE dim_product AS\nSELECT ...;\n\nCREATE TABLE fact_order_line AS\nSELECT ...;\n",
 solution="""CREATE TABLE dim_customer AS
SELECT ROW_NUMBER() OVER (ORDER BY customer_email) AS customer_key,
       customer_email AS email, customer_name AS name, customer_region AS region
FROM (SELECT DISTINCT customer_email, customer_name, customer_region FROM raw_orders);

CREATE TABLE dim_product AS
SELECT ROW_NUMBER() OVER (ORDER BY product_sku) AS product_key,
       product_sku AS sku, product_name AS name, category
FROM (SELECT DISTINCT product_sku, product_name, category FROM raw_orders);

CREATE TABLE fact_order_line AS
SELECT r.order_id, r.order_date, c.customer_key, p.product_key, r.qty, r.qty * r.unit_price AS revenue
FROM raw_orders r
JOIN dim_customer c ON c.email = r.customer_email
JOIN dim_product p ON p.sku = r.product_sku;""",
 hints=["Dimensions hold descriptive attributes, one row per entity, with a surrogate key (ROW_NUMBER works here).","The fact table keeps the measures (qty, revenue) and foreign keys to each dimension, looked up by joining raw rows to the dimensions on their natural keys."],
 ordered=True))

SQL.append(dict(
 id="sql-debug-fanout", title="Fix the revenue report that double counts", lang="sql", difficulty="Medium",
 topics=["DBG-SQL","SQL-JOIN"], kind="debug",
 prompt="""<p>This report is supposed to show, per customer, total <code>revenue</code> from all their orders and the number of <code>shipments</code> sent in 2026. Finance says the revenue is too high for some customers and missing for others.</p>
<p>Find and fix the bugs. Return <code>customer_id</code>, <code>revenue</code>, <code>shipments_2026</code>, sorted by <code>customer_id</code>, with every customer who has an order.</p>""",
 setup="""CREATE TABLE orders (order_id INTEGER, customer_id INTEGER, amount DOUBLE);
INSERT INTO orders VALUES (1,10,100.0),(2,10,50.0),(3,11,200.0),(4,12,80.0),(5,13,40.0);
CREATE TABLE shipments (shipment_id INTEGER, order_id INTEGER, shipped_at DATE);
INSERT INTO shipments VALUES (900,1,'2026-01-05'),(901,1,'2026-01-09'),(902,2,'2025-12-30'),(903,3,'2026-02-01'),(904,3,'2026-02-02'),(905,3,'2026-02-03'),(906,5,'2025-11-11');""",
 tables=["orders","shipments"],
 starter="""SELECT o.customer_id,
       SUM(o.amount) AS revenue,
       COUNT(s.shipment_id) AS shipments_2026
FROM orders o
LEFT JOIN shipments s ON s.order_id = o.order_id
WHERE s.shipped_at >= DATE '2026-01-01'
GROUP BY o.customer_id
ORDER BY o.customer_id;""",
 solution="""WITH ship AS (
  SELECT order_id, COUNT(*) AS n
  FROM shipments
  WHERE shipped_at >= DATE '2026-01-01'
  GROUP BY order_id
)
SELECT o.customer_id,
       SUM(o.amount) AS revenue,
       COALESCE(SUM(ship.n), 0) AS shipments_2026
FROM orders o
LEFT JOIN ship ON ship.order_id = o.order_id
GROUP BY o.customer_id
ORDER BY o.customer_id;""",
 hints=["Bug 1: an order with three shipments joins to three rows, so its amount is summed three times. Aggregate shipments per order before joining.","Bug 2: a WHERE condition on the right table of a LEFT JOIN removes the unmatched rows, turning it into an inner join. Move the filter into the join or a subquery."],
 ordered=True))

SQL.append(dict(
 id="sql-mgmt-chain", title="Each employee's management chain", lang="sql", difficulty="Medium",
 topics=["SQL-RECUR"],
 prompt="""<p>Return <code>emp_id</code>, <code>name</code>, <code>chain</code> and <code>depth</code> for every employee. <code>chain</code> lists their managers from direct manager up to the top, joined with <code>' &gt; '</code> (for example <code>'Priya &gt; Omar'</code>). <code>depth</code> is how many managers are above them.</p>
<p>The top of the company has <code>manager_id</code> NULL, an empty chain <code>''</code> and depth 0. Sort by <code>emp_id</code>.</p>""",
 setup="""CREATE TABLE employees (emp_id INTEGER, name VARCHAR, manager_id INTEGER);
INSERT INTO employees VALUES (1,'Omar',NULL),(2,'Priya',1),(3,'Quinn',1),(4,'Rosa',2),(5,'Sam',4),(6,'Tara',3),(7,'Uma',4);""",
 tables=["employees"],
 starter="WITH RECURSIVE up AS (\n  -- anchor: each employee and their direct manager\n  SELECT emp_id AS start_id, manager_id AS mgr_id, 1 AS lvl\n  FROM employees\n  UNION ALL\n  -- recursive step: walk one level up\n  SELECT ...\n)\nSELECT * FROM up;\n",
 solution="""WITH RECURSIVE up AS (
  SELECT emp_id AS start_id, manager_id AS mgr_id, 1 AS lvl
  FROM employees WHERE manager_id IS NOT NULL
  UNION ALL
  SELECT u.start_id, e.manager_id, u.lvl + 1
  FROM up u JOIN employees e ON e.emp_id = u.mgr_id
  WHERE e.manager_id IS NOT NULL
)
SELECT e.emp_id, e.name,
       COALESCE(STRING_AGG(m.name, ' > ' ORDER BY u.lvl), '') AS chain,
       COUNT(m.emp_id) AS depth
FROM employees e
LEFT JOIN up u ON u.start_id = e.emp_id
LEFT JOIN employees m ON m.emp_id = u.mgr_id
GROUP BY e.emp_id, e.name
ORDER BY e.emp_id;""",
 hints=["The anchor gives each employee's direct manager. The recursive step joins back to employees to find that manager's manager.","Keep a level counter so you can order the names in the chain with STRING_AGG(name, ' > ' ORDER BY lvl)."],
 ordered=True))

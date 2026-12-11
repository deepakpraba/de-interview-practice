DESIGN = [dict(
 id="des-batch-warehouse", title="Design a daily batch pipeline into a warehouse", lang="design", difficulty="Medium",
 topics=["DES-BATCH"],
 prompt="""<p>An online store runs on Postgres (orders, order_items, customers, products; about 2 million new order rows a day). Analysts want a cloud warehouse with daily sales dashboards ready by 7 AM, and the ability to fix and rerun any past day.</p>
<p>Write your design in the sections below as you would talk it through in an interview, then compare with the model answer and score yourself.</p>""",
 sections=[
  dict(key="req", label="Requirements and scale", model="Clarify: freshness (daily by 7 AM, so batch is fine), volume (about 2M rows a day, small for a warehouse), history needed, who consumes it, SLAs, and late or updated orders (orders change status after they're placed).", rubric="Asked about freshness, volume, updates to old rows and consumers before designing."),
  dict(key="ingest", label="Sources and ingestion", model="Extract incrementally by updated_at (or use CDC like Debezium if deletes matter) from a read replica, never the primary. Land raw files in object storage (S3/GCS) partitioned by extract date, as Parquet.", rubric="Incremental extract with a watermark or CDC, from a replica, landed raw first."),
  dict(key="model", label="Storage and modeling", model="Raw (bronze) as landed; cleaned staging (silver); star schema marts (gold): fact_order_line at order-line grain, dim_customer (SCD2 if region/tier history matters), dim_product, dim_date.", rubric="Layered storage and a star schema with a stated fact grain."),
  dict(key="transform", label="Transformations and orchestration", model="ELT in the warehouse with dbt models; Airflow DAG: extract → load raw → dbt run → dbt test → refresh dashboards. Incremental models MERGE on order_line_id so reruns are idempotent. Schedule at 2 AM to leave buffer.", rubric="Named orchestration with task order, and idempotent incremental loads (MERGE or partition overwrite)."),
  dict(key="quality", label="Data quality and monitoring", model="dbt tests (unique, not_null, relationships), row count and revenue reconciliation against source, freshness checks, alerts to Slack/PagerDuty when the 7 AM SLA is at risk.", rubric="Specific checks plus alerting tied to the SLA."),
  dict(key="failure", label="Failure handling and backfills", model="Retries with backoff per task; each run is parameterized by logical date so any day can be rerun; backfill by running the DAG for a date range; partition overwrite keeps reruns safe.", rubric="Retries, parameterized runs, and a safe backfill story."),
  dict(key="tradeoffs", label="Trade-offs", model="Batch vs streaming (batch is cheaper and meets the SLA); ELT vs ETL (warehouse compute is simpler to maintain); CDC vs updated_at (CDC catches deletes but adds infrastructure).", rubric="Named at least two trade-offs with a reason for the choice."),
 ],
 hints=["Start by asking questions: how fresh, how big, do old rows change, who uses it?","Walk the data left to right: source → landing → staging → marts → dashboards, then cover quality, failures and backfills."],
)]

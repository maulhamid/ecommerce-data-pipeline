{{ config(materialized='table') }}

SELECT
    oi.order_id,
    oi.order_item_id,
    oi.product_id,
    oi.seller_id,
    o.customer_id,
    oi.shipping_limit_date,
    o.order_purchase_timestamp,
    o.order_status,
    oi.price,
    oi.freight_value,
    oi.total_item_value
FROM {{ ref('int_order_items_enriched') }} oi
LEFT JOIN {{ ref('dim_customers') }} c
    ON oi.customer_id = c.customer_id
LEFT JOIN {{ ref('dim_products') }} p
    ON oi.product_id = p.product_id
LEFT JOIN {{ ref('dim_sellers') }} s
    ON oi.seller_id = s.seller_id
LEFT JOIN {{ ref('stg_orders') }} o
    ON oi.order_id = o.order_id
